# Rampa — auditorías de accesibilidad web

- **Estado:** operativo en GitHub Actions; web pendiente de publicar (faltan secretos de Cloudflare).
- **Repositorio / carpeta:** `juanmantorronteras-hue/leeluz` (privado) → `rampa/`. Memoria del proyecto: `CLAUDE.md` en la raíz.
- **Objetivo:** vender auditorías de accesibilidad (WCAG 2.2 AA / EN 301 549) a tiendas online y empresas afectadas por la EAA (Ley 11/2023) y por la ADA.
- **Cómo gana dinero:**
  - escaneo gratis (para captar) → auditoría completa 190 €;
  - monitorización 39 €/mes;
  - corrección desde 490 €;
  - también vía plataformas freelance.

## Mapa del código (repo privado)
| Ruta | Qué es |
|---|---|
| `rampa/auditor/auditar.mjs`, `informe.mjs`, `reglas.mjs` | Auditor: Playwright + axe-core 4.14 + 3 pruebas propias. Informe HTML bilingüe con puntuación, prioridades, mapeo WCAG/EN 301 549 y borrador de declaración |
| `rampa/web/construir.py`, `contenido.py` | Generan la web ES/EN, las guías, el barómetro, el sitemap y robots |
| `rampa/functions/api/solicitud.js` | API del formulario (Cloudflare Pages Function): validación, antispam, límite de envíos, guardado en KV y aviso por Telegram |
| `rampa/herramientas/solicitudes.py` | Pasa las solicitudes de KV a pedidos y al CRM; acuse para los servicios de pago |
| `rampa/herramientas/procesar_pedidos.py` | Audita, publica el informe en un enlace secreto y envía el email del escaneo gratuito |
| `rampa/herramientas/vigilar.py`, `resumen.py`, `publicar.py` | Disponibilidad, resumen diario por Telegram, despliegue a Cloudflare |
| `rampa/herramientas/radar.py`, `empresas.py` | Ofertas públicas de trabajo; escaneo de empresas españolas (Wikidata) para el barómetro |
| `rampa/crm/pipeline.csv` | CRM (privado; nunca se copia aquí) |
| `rampa/ventas/*.md` | Canales legales, perfiles freelance, plantillas de email, objeciones, contenido, guion de llamada |
| `rampa/AGENTE.md` | Instrucciones del agente diario de Claude |
| `.github/workflows/rampa.yml` | Ciclo cada 2 h + ciclo diario 06:17 UTC |

## Automatizaciones
- **Cada 2 h** (GitHub Actions):
  1. solicitudes;
  2. escaneo;
  3. email;
  4. CRM;
  5. despliegue (si cambió algo);
  6. vigilancia.
- **Diario:** radar de ofertas y resumen por Telegram.
- **Diario 08:38, hora de Madrid** (tarea programada de Claude): Gmail → borradores, seguimientos y propuestas para el radar. No envía nada.

## Secretos (en el repo leeluz)
| Secreto | Estado |
|---|---|
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | configurados |
| `EMAIL_REMITENTE`, `EMAIL_APP_PASSWORD` | configurados |
| `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` | **faltan** |

## Qué falta
Ver [TASKS.md](../TASKS.md) y [NEEDS_USER_ACTION.md](../NEEDS_USER_ACTION.md).

## Reglas específicas
- **Pruebas automáticas:** detectan solo una parte de los problemas. Nunca vender "cumplimiento garantizado".
- **Barómetro:**
  - no publicar nombres de empresas escaneadas;
  - las cifras son mínimos y llevan su metodología.
- **Emails automáticos:**
  - solo a quien los pidió;
  - con línea de baja.

**Última actualización:** 2026-12-14 · Claude
