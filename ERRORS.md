# ERRORS

_Lo más reciente arriba. Solo se añade._

## E-019 · 2026-12-15 · Claude · Fechas adelantadas un día
- Varias entradas decían 16/12 cuando el trabajo era del 15/12 (fecha real del sistema). Corregido en ambos repositorios.
- **Prevención:** usar la fecha del sistema (`date`), no deducirla.

## E-016 · 2026-12-14 · Rampa · Gmail SMTP corta la conexión desde GitHub Actions
- **Síntoma:** `SMTPServerDisconnected` al iniciar sesión (puertos 465 y 587). El remitente es @gmail.com y la clave tiene 16 caracteres.
- **Causa probable:** Google bloquea los inicios de sesión SMTP desde IPs de centros de datos, o la contraseña de aplicación está revocada. En noviembre tampoco funcionó.
- **Solución:**
  - se añade Brevo (API por HTTPS, plan gratuito de 300 emails/día) como vía principal; falta la clave del dueño;
  - respaldo: el texto del email llega al dueño por Telegram.
- **Estado:** pendiente del dueño.

## E-015 · 2026-12-14 · Rampa · El ciclo fallaba sin registro legible
- **Síntoma:** la API de Actions no da los logs desde el contenedor de Claude.
- **Solución:**
  - el ciclo escribe `rampa/estado/ciclo.log` y lo guarda siempre;
  - un fallo de email ya no tumba el ciclo.
- **Estado:** resuelto.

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

## E-017 · 2026-12-15 · Rampa · La propuesta del radar afirmaba un escaneo que no se había hecho
- **Síntoma:** el borrador para Freelancer decía «I already ran a quick automated scan of your site…» siempre que la oferta incluía una web, aunque nadie la hubiera escaneado.
- **Riesgo:** afirmación falsa ante un posible cliente.
- **Solución:** el radar escanea de verdad la portada pública (auditor en modo gratuito) y cita sus cifras; si no puede, no menciona ningún escaneo. Se corrigió el borrador antiguo.
- **Estado:** resuelto.

## E-018 · 2026-12-15 · Rampa · Un ciclo perdía sus resultados en silencio
- **Síntoma:** dos ejecuciones seguidas de `rampa.yml`. La segunda partía del commit del push (más viejo que `main`), su `git pull --rebase` chocaba con lo guardado por la primera, los 3 reintentos fallaban y el paso terminaba en verde.
- **Solución:**
  - cada ciclo hace `git pull --ff-only origin main` al empezar;
  - al guardar usa `-X theirs` (son ficheros generados);
  - si aun así no puede guardar, falla y avisa por Telegram.
- **Estado:** corregido; pendiente de verlo funcionar en la siguiente ejecución.
