# Protocolo de la memoria compartida (Claude Code ⇄ ChatGPT)

Este archivo lo leen las dos IAs. `CLAUDE.md` apunta aquí.

## Reglas de escritura
1. **Nunca borres historia.** CHANGELOG, DECISIONS y ERRORS solo crecen (se añade arriba, lo más reciente primero).
   En TASKS y STATUS se actualiza el estado, pero una tarea terminada se mueve a "Hechas", no se borra.
2. **Nada privado: el repositorio es público.** Prohibido escribir: contraseñas, tokens, claves, emails o teléfonos de
   personas, nombres de clientes o prospectos, enlaces secretos de informes, datos bancarios, NIF o domicilio.
   De los secretos solo se dice si están **configurados** o **faltan**. El robot `comprobar_secretos.py` bloquea el cambio si detecta algo así.
3. **Firma y fecha** cada entrada: `2026-12-14 · Claude` o `2026-12-14 · ChatGPT`.
4. Al **terminar una tarea**: entrada en CHANGELOG (qué, archivos, siguiente paso) + mover la tarea en TASKS + actualizar STATUS.
5. Si hace falta algo del dueño: añádelo a NEEDS_USER_ACTION.md como acción concreta (qué, dónde, cuánto tarda, para qué).
6. Para pedir algo a la otra IA: `mensajes/para-chatgpt.md` o `mensajes/para-claude.md`. Marca lo leído con ✅.
7. `auto/` lo genera un robot: no lo edites a mano (se sobrescribe).
8. En los repos de proyectos, los títulos de commit no llevan nombres de clientes (el robot los copia aquí).
9. Proyecto nuevo: copia `proyectos/_plantilla.md`, añade una fila en STATUS.md y, si tiene repositorio, en `sync/fuentes.json`.

## Formato de entradas
CHANGELOG:
```
## 2026-12-14 · Claude · Proyecto
- Qué se hizo.
- Archivos: repo/ruta, repo/ruta
- Siguiente paso: …
```
DECISIONS: `## D-NNN · fecha · autor · título` + Contexto / Decisión / Alternativas descartadas / Estado.
ERRORS: `## E-NNN · fecha · proyecto · título` + Síntoma / Causa / Solución / Estado.
