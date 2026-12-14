#!/usr/bin/env python3
"""Robot de sincronización: lee los repositorios de sync/fuentes.json con un token de SOLO LECTURA
(SYNC_READ_TOKEN) y escribe en auto/ un resumen SIN DATOS PRIVADOS: presencia de secretos, estado de
ejecuciones, títulos de commits y conteos agregados. Nunca copia filas de CSV, emails ni nombres."""
import csv, io, json, os, re, sys, urllib.error, urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
AUTO = RAIZ / "auto"
TOKEN = os.environ.get("SYNC_READ_TOKEN", "")
AHORA = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
# Lo que nunca debe salir de un título de commit
LIMPIAR = [re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), re.compile(r"https?://\S+")]


def api(ruta, crudo=False):
    req = urllib.request.Request("https://api.github.com" + ruta, headers={
        "Authorization": f"Bearer {TOKEN}", "X-GitHub-Api-Version": "2022-11-28",
        "Accept": "application/vnd.github.raw" if crudo else "application/vnd.github+json", "User-Agent": "chatxclaude-sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        b = r.read()
        return b.decode("utf-8", "replace") if crudo else json.loads(b)


def autor(n):
    """Solo se muestran IAs y robots; cualquier persona aparece como 'dueño' (privacidad)."""
    return n if n == "Claude" or n.endswith("-bot") or n.endswith("[bot]") else "dueño"


def limpio(t):
    for p in LIMPIAR:
        t = p.sub("[…]", t)
    return t.replace("|", "/")[:120]


def fuente(f, avisos):
    repo, rama = f["repo"], f.get("rama", "main")
    l = [f"# {f['nombre']} — estado automático", "", f"_Sincronizado: {AHORA} · rama `{rama}`. No editar a mano._", ""]
    dest = AUTO / f["nombre"]
    dest.mkdir(parents=True, exist_ok=True)
    for ruta in f.get("copiar", []):
        try:
            txt = api(f"/repos/{repo}/contents/{ruta}?ref={rama}", crudo=True)
            (dest / Path(ruta).name).write_text(txt, encoding="utf-8")
            l += [f"## {ruta}", "", txt.strip().replace("# ", "### ", 1), ""]
        except urllib.error.HTTPError as e:
            l += [f"## {ruta}", "", f"(no disponible: HTTP {e.code})", ""]
    for ruta in f.get("json_estado", []):
        try:
            d = json.loads(api(f"/repos/{repo}/contents/{ruta}?ref={rama}", crudo=True))
            l += [f"## Disponibilidad ({ruta})", "", "| Objetivo | Estado |", "|---|---|"]
            for k, v in d.get("objetivos", {}).items():
                if k.startswith("cliente:"):
                    k = "cliente (anónimo)"
                l.append(f"| {k} | {'🟢 OK' if v.get('ok') else '🔴 caído / sin publicar'} |")
            l += [f"", f"Último cambio de estado: {d.get('cambio', '?')}", ""]
        except urllib.error.HTTPError as e:
            l += [f"## {ruta}", "", f"(no disponible: HTTP {e.code})", ""]
    for c in f.get("conteos", []):
        try:
            filas = list(csv.DictReader(io.StringIO(api(f"/repos/{repo}/contents/{c['archivo']}?ref={rama}", crudo=True))))
            cnt = Counter((r.get(c["columna"]) or "—").split(" (")[0] for r in filas)
            l += [f"## {c['titulo']}", "", f"Total: **{len(filas)}**" + ("" if filas else " (vacío)"), ""]
            l += [f"- {k}: {v}" for k, v in cnt.most_common()] + [""]
        except urllib.error.HTTPError as e:
            l += [f"## {c['titulo']}", "", f"(no disponible: HTTP {e.code})", ""]
    for c in f.get("contar_archivos", []):
        try:
            n = len([x for x in api(f"/repos/{repo}/contents/{c['carpeta']}?ref={rama}") if x["name"].endswith(".json")])
        except urllib.error.HTTPError as e:
            n = 0 if e.code == 404 else f"? (HTTP {e.code})"
        l += [f"- {c['titulo']}: **{n}**"]
    l.append("")
    try:
        runs = api(f"/repos/{repo}/actions/runs?per_page=8")["workflow_runs"]
        l += ["## Últimas ejecuciones de GitHub Actions", "", "| Fecha | Flujo | Evento | Resultado |", "|---|---|---|---|"]
        l += [f"| {r['created_at'][:16].replace('T', ' ')} | {limpio(r['name'])} | {r['event']} | {r.get('conclusion') or r['status']} |" for r in runs]
        l.append("")
    except urllib.error.HTTPError as e:
        l += ["## Últimas ejecuciones", "", f"(sin permiso de lectura de Actions en el token: HTTP {e.code}; opcional)", ""]
        avisos.append(f"{f['nombre']}: el token no puede leer Actions (opcional: añade 'Actions: Read-only').")
    commits = api(f"/repos/{repo}/commits?sha={rama}&per_page=15")
    l += ["## Últimos commits (solo título)", "", "| Fecha | Autor | Título |", "|---|---|---|"]
    l += [f"| {c['commit']['author']['date'][:10]} | {autor(c['commit']['author']['name'])} | {limpio(c['commit']['message'].splitlines()[0])} |" for c in commits]
    (dest / "resumen.md").write_text("\n".join(l) + "\n", encoding="utf-8")


def main():
    AUTO.mkdir(exist_ok=True)
    cfg = json.loads((RAIZ / "sync" / "fuentes.json").read_text())
    estado = ["# Estado del robot de sincronización", "", f"Última ejecución: **{AHORA}**", ""]
    if not TOKEN:
        estado += ["⚠️ **Falta el secreto `SYNC_READ_TOKEN`**: no se pueden leer los repositorios privados.",
                   "Cómo crearlo: [NEEDS_USER_ACTION.md](../NEEDS_USER_ACTION.md), punto 2."]
        (AUTO / "estado-sync.md").write_text("\n".join(estado) + "\n", encoding="utf-8")
        print("Sin token: solo se actualiza estado-sync.md")
        return
    avisos, ok = [], []
    for f in cfg["fuentes"]:
        try:
            fuente(f, avisos); ok.append(f["nombre"])
        except urllib.error.HTTPError as e:
            avisos.append(f"{f['nombre']}: HTTP {e.code} " + ("(token caducado o sin acceso a este repo)" if e.code in (401, 403, 404) else ""))
    estado += [f"Fuentes sincronizadas: {', '.join(ok) or 'ninguna'}", ""] + [f"- ⚠️ {a}" for a in avisos]
    (AUTO / "estado-sync.md").write_text("\n".join(estado) + "\n", encoding="utf-8")
    print("\n".join(estado))


if __name__ == "__main__":
    sys.exit(main())
