#!/usr/bin/env python3
"""Bloquea cambios con información privada en este repositorio público: tokens, claves, contraseñas,
emails personales y teléfonos. Sale con error (y el commit no se acepta en la comprobación) si encuentra algo."""
import re, subprocess, sys
from pathlib import Path

PATRONES = {
    "token de GitHub": r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}",
    "token de bot de Telegram": r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b",
    "clave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "clave de AWS": r"\bAKIA[0-9A-Z]{16}\b",
    "clave de Google": r"\bAIza[0-9A-Za-z_-]{35}\b",
    "clave de OpenAI/Anthropic": r"\bsk-(ant-)?[A-Za-z0-9_-]{20,}",
    "contraseña escrita": r"(?i)(password|contraseña|passwd|app_password)\s*[:=]\s*['\"]?[^\s'\"<>`]{6,}",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "teléfono": r"\+34[\s-]?\d{3}[\s-]?\d{3}[\s-]?\d{3}|\b[6789]\d{2}\s\d{3}\s\d{3}\b",
    "IBAN": r"\bES\d{2}[\s]?\d{4}[\s]?\d{4}[\s]?\d{2}[\s]?\d{10}\b",
}
PERMITIDOS = re.compile(r"noreply|no-reply|example\.(com|org|es)|users\.noreply\.github\.com")


def main():
    raiz = Path(__file__).resolve().parent.parent
    archivos = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=raiz, capture_output=True, text=True).stdout.split()
    fallos = []
    for a in archivos:
        if a == "scripts/comprobar_secretos.py":
            continue
        try:
            txt = (raiz / a).read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for n, linea in enumerate(txt.splitlines(), 1):
            for tipo, p in PATRONES.items():
                for m in re.finditer(p, linea):
                    if tipo == "email" and PERMITIDOS.search(m.group(0)):
                        continue
                    if tipo == "contraseña escrita" and re.search(r"configurad|falta|FALTA|ok\b", linea):
                        continue
                    fallos.append(f"{a}:{n}: posible {tipo}")
    if fallos:
        print("❌ Posible información privada (no se muestra el valor):\n" + "\n".join(fallos))
        sys.exit(1)
    print(f"✅ Sin secretos ni datos personales en {len(archivos)} archivos.")


if __name__ == "__main__":
    main()
