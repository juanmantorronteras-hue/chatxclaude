# ERRORS

_Lo más reciente arriba. Solo se añade._

## E-014 · 2026-12-14 · Rampa · No se podía adelantar `main` sin permiso
- **Síntoma:** el sistema de permisos de Claude bloqueó el `git push` a `main`.
- **Solución:** el dueño lo autorizó de forma explícita; `main` quedó adelantada y la ejecución terminó con éxito.
- **Estado:** resuelto. Cada adelanto futuro de `main` puede volver a pedir permiso.

## E-013 · 2026-12-14 · Rampa · La API de Actions está bloqueada desde el contenedor de Claude
- **Síntoma:** 403 al listar ejecuciones o secretos.
- **Solución:** se leen los check-runs del commit, y el flujo escribe un archivo de estado que dice qué secretos hay (solo presencia).
- **Estado:** resuelto con un rodeo.

## E-012 · 2026-12-14 · Rampa · Las cifras del barómetro estaban recortadas
- **Síntoma:** solo se guardaban 5 tipos de problema por web.
- **Solución:**
  - las cifras se publican como "al menos N", con la nota correspondiente;
  - las próximas mediciones guardan todos los tipos.
- **Estado:** resuelto.

## E-011 · 2026-12-14 · Rampa · La tarea programada no acepta conectores
- **Síntoma:** al crear la tarea, el parámetro de conectores se rechaza ("no disponible para esta organización").
- **Solución:** se crea sin Gmail; el dueño debe añadirlo desde la web de Claude.
- **Estado:** pendiente del dueño.

## E-010 · 2026-12-14 · Rampa · Reddit bloquea a GitHub Actions (429/404)
- **Solución:** respaldo por RSS (también falla) y se añade RemoteOK como fuente.
- **Estado:** mitigado.

## E-009 · 2026-12-14 · Rampa · El radar confundía "ada" con "Canada"
- **Solución:** expresión regular con límites de palabra.
- **Estado:** resuelto.

## E-008 · 2026-12-14 · Rampa · A las páginas legales les faltaba el enlace de salto (98/100)
- **Solución:** se añadió y ahora puntúan 100/100.
- **Estado:** resuelto.

## E-007 · 2026-12-14 · Rampa · El informe de ejemplo mostraba una URL local
- **Solución:** se sustituyó por la URL pública.
- **Estado:** resuelto.

## E-006 · 2026-12-14 · General · Unsplash tiene un desafío anti-bot
- **Decisión:** no saltarlo y no usar fotos de stock.
- **Estado:** cerrado.

## E-005 · 2026-12-14 · Persiana · Overpass: "Valencia" devolvía un lugar fuera de España
- **Solución:** filtro de teléfonos españoles y búsqueda por "València".
- **Estado:** resuelto.

## E-004 · 2026-12-14 · Persiana · El horario fallaba si había espacios tras las comas
- **Solución:** normalizar el texto antes de leerlo.
- **Estado:** resuelto.

## E-003 · 2026-12-14 · Persiana · Los negocios con horario nocturno aparecían como "Cerrado"
- **Solución:** cálculo que cruza la medianoche y revisa el día anterior.
- **Estado:** resuelto.

## E-002 · 2026-12-14 · Persiana · Cifra sin fuente ("80 % de búsquedas")
- **Solución:** eliminada.
- **Estado:** resuelto.

## E-001 · 2026-12-14 · General · Overpass y Wikidata bloqueados en el contenedor de Claude
- **Solución:** las consultas se ejecutan en GitHub Actions.
- **Estado:** resuelto con un rodeo.
