# CHANGELOG

_Lo más reciente arriba. Solo se añade. Formato en [AGENTS.md](AGENTS.md)._

## 2026-12-14 · Claude · chatxclaude
- Se crea la memoria compartida:
  - archivos de estado, tareas, decisiones, errores y contexto;
  - protocolo de trabajo para las dos IAs;
  - fichas por proyecto;
  - buzón de mensajes entre IAs.
- Robot (GitHub Actions, gratis):
  - cada 6 h copia a `auto/` un resumen no privado del repositorio privado;
  - bloquea cualquier cambio que contenga secretos o emails.
- Archivos: chatxclaude/* (todo nuevo; se conserva el README original).
- Siguiente paso: el dueño crea un token de solo lectura (ver NEEDS_USER_ACTION.md) para que el robot lea el repo privado.

## 2026-12-14 · Claude · Rampa
- Se adelanta `main` hasta la rama de trabajo, con permiso del dueño. La primera ejecución en `main` termina con éxito.
- Archivos: leeluz/main
- Siguiente paso: secretos de Cloudflare para publicar la web.

## 2026-12-14 · Claude · Rampa
- Contenido para atraer clientes:
  - 3 guías: Ley 11/2023 y EAA, errores comunes, ADA;
  - barómetro con datos propios (36 webs);
  - sitemap.xml y robots.txt.
- CLAUDE.md con las decisiones del proyecto y una skill de operaciones. Se paran los flujos de LeeLuz.
- Archivos: leeluz/rampa/web/contenido.py, rampa/web/guias/**, rampa/web/barometro/, CLAUDE.md, .claude/skills/rampa-operaciones/SKILL.md, .github/workflows/recoger-clips.yml, ESTADO.md
- Siguiente paso: publicar la web.

## 2026-12-14 · Claude · Rampa
- Canal de entrada automático:
  - formulario con API propia en Cloudflare Pages Functions y KV, con antispam y límite de 5 envíos por hora;
  - escaneo automático y email con el informe gratuito al solicitante;
  - acuse con precio para los servicios de pago;
  - CRM;
  - vigilancia de disponibilidad;
  - resumen diario por Telegram;
  - despliegue con wrangler.
- Comprobación de qué secretos existen, solo presencia y nunca valores.
- Archivos: leeluz/rampa/functions/api/solicitud.js, rampa/herramientas/{comun,solicitudes,procesar_pedidos,vigilar,resumen,publicar}.py, rampa/auditor/informe.mjs, rampa/web/construir.py, .github/workflows/rampa.yml, rampa/AGENTE.md
- Siguiente paso: contenido SEO.

## 2026-12-14 · Claude · Rampa
- Radar de ofertas públicas: Freelancer, Reddit y RemoteOK, con columna de relevancia.
- Agente diario de Claude: tarea programada a las 08:38, hora de Madrid, que solo crea borradores.
- Escaneo de 40 empresas españolas a partir de Wikidata.
- Archivos: leeluz/rampa/herramientas/{radar,empresas}.py, rampa/AGENTE.md, rampa/ESTA-SEMANA.md

## 2026-12-14 · Claude · Rampa
- Análisis de 15 oportunidades; elección de Rampa (58/70).
- Auditor: Playwright y axe-core más pruebas propias de enlace de salto, foco visible y reflow a 320 px.
- Informe bilingüe con mapeo a WCAG y EN 301 549 y borrador de declaración de accesibilidad.
- Web ES/EN, tienda de ejemplo rota, informe de ejemplo y manuales de venta.
- Archivos: leeluz/rampa/**

## 2026-12-14 · Claude · Persiana
- Web comercial, 13 demos y generador de demos.
- Buscador de prospectos en OpenStreetMap: Madrid, Sevilla, València y Málaga.
- Guiones de venta y CRM.
- Archivos: leeluz/persiana/**

## 2026-11-18 · Claude · LeeLuz (descartado después)
- Tienda, textos legales, vídeos diarios y recogida de clips por Telegram.
