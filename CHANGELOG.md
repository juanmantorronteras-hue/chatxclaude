# CHANGELOG

_Lo más reciente arriba. Solo se añade. Formato en [AGENTS.md](AGENTS.md)._

## 2026-12-17 (noche, 2) · Claude · Persiana: demo 3D de automoción optimizada y cerrada
- Coche optimizado (1 archivo de 1,87 MB, 147.000 triángulos, de 115 a 39 órdenes de dibujo), sin tirones al cambiar de zona
  o color (peor tirón: de 366 a 17 ms) y nitidez adaptable. Firefox: de 17–22 a 60 fps. Página: de 3,7 a 2,6 MB.
- Probada en Chrome, Edge, Firefox y WebKit (escritorio y móvil). Sin probar en un iPhone ni en un Android modesto reales.
- Precios separados por origen (Córdoba, otras ciudades, estimación). 24/24 pruebas. Nada publicado. Demo cerrada.
- Archivos: leeluz/persiana/ (web/demos/laca-detailing, herramientas/modelo-laca, DISENO-PREMIUM § 6).

## 2026-12-17 (noche) · Claude · Persiana: demo 3D de automoción rediseñada
- Coche conceptual detallado con licencia CC BY 4.0 (sin marcas), identidad nueva, fotos con licencia gratuita, zoom y precios
  de ejemplo contrastados con fuentes públicas. 60 fps en PC; pesa ~3,5 MB sin fotos (antes 215 KB).
- 22/22 pruebas. Generador y Rampa sin tocar. Nada publicado.
- Archivos: leeluz/persiana/ (web/demos/laca-detailing, DISENO-PREMIUM § 5, PRECIOS-REFERENCIA-LACA, capturas/).

## 2026-12-17 (tarde) · Claude · Persiana: demo estrella 3D
- Nueva demo de muestra de automoción (detailing y mecánica, negocio ficticio, `noindex`):
  - coche 3D propio modelado en código (Three.js, MIT, versión fijada; sin modelos descargados ni marcas reales);
  - zonas tocables con servicio, precio y duración;
  - antes/después de corrección de pintura sobre el propio coche;
  - presupuesto al momento;
  - respaldo sin WebGL, movimiento reducido y ficha anclada en móvil.
- Probada en 6 tamaños (360–1920 px), con tacto y teclado. 0 errores de consola, ~215 KB, 60 fps.
- Investigación de diseño y tecnologías gratuitas (GSAP es gratis también para uso comercial desde 2025; las animaciones por
  scroll en CSS ya funcionan en Chrome, Safari 26 y Firefox 159) y plan para dar a cada sector un "momento estrella"
  propio en vez de una plantilla: `persiana/DISENO-PREMIUM.md`.
- Persiana: 21/21 pruebas. Generador intacto. No se ha publicado nada.

## 2026-12-17 · Claude · Persiana
- Persiana reactivada como proyecto prioritario por el dueño. Objetivo: 300 € cobrados antes del 20/01/2027.
- Auditoría con pruebas reales: web en móvil (360 y 375 px), 16 páginas sin enlaces rotos, generador (reproduce las 13 demos),
  buscador probado en vivo contra OpenStreetMap, 1.059 prospectos analizados por sector.
- Arreglado: fisios y osteópatas clasificados como estética; demos de negocios reales retiradas de la web publicable;
  web sin afirmaciones inventadas ni precios tachados no reales; fuente del INE verificada (nota del 22/10/2026);
  botón de cabecera en móvil; formulario sin contacto; aviso legal en las webs de clientes; año automático.
- Añadido: 16 pruebas automáticas (pasan 16/16; con el código anterior fallan 7), CRM con respuesta y cobro,
  10 negocios prioritarios con guion por sector, plan de 300 € y publicación manual de 1 clic con comprobaciones.
- No se ha contactado a nadie, no se ha publicado nada y no se ha tocado Rampa.
- Archivos: leeluz/persiana/ (STATUS, TASKS, CHANGELOG, PLAN-300, INFORME-AUDITORIA-2026-12-17, ventas/08, pruebas/),
  leeluz/.github/workflows/persiana-web.yml
- Siguiente paso: el dueño crea un Gmail para Persiana, confirma si hará llamadas (D-019) y empieza el 18/12.

## 16/12 · Rampa: captación en Workana y agente diario
- Agente diario: la ejecución de la mañana falló (la rutina no recibe el repositorio). Reescrito para trabajar solo con Gmail y búsquedas web; probado a mano y funciona.
- GitHub Actions: 6 h sin ciclos programados; se añade un segundo cron en horas impares.
- Workana: perfil aceptado (según el dueño). 7 propuestas personalizadas preparadas; 0 enviadas, porque Workana bloquea al servidor y se envían con Claude en Chrome del dueño.
- Freelancer: unos 90 proyectos activos revisados por API; ninguno encaja. Respuestas de clientes: 0.

## 15/12 (22 h) · Rampa: fase de captación
- Freelancer comprobado con su API: 0 ofertas de accesibilidad abiertas; la de 750–1.500 USD sigue abierta pero con 366 pujas y requisitos que no cumplimos.
- Radar rápido de Freelancer en cada ciclo con aviso inmediato por Telegram (probado en Actions).
- Material para agencias publicado: informe de ejemplo en marca blanca, PDF de colaboración con precios y plantilla de respuesta.
- Propuestas enviadas: 0 (faltan las cuentas del dueño). Respuestas: 0.

## 15/12 (noche) · Rampa: sesión intensiva
- Auditor con 7 comprobaciones propias más, informes con marca blanca, comparación mensual y consejos en inglés.
- Web y PDF con oferta para agencias; investigación de mercado con fuentes; radar ampliado; agente diario con Gmail.
- Comprobado en producción: portada, versión inglesa, informe de ejemplo, PDF y API.

## 2026-12-15 · Claude · Rampa — estrategia sin llamadas
- **Decisión del dueño:** no hará llamadas. Solo contacto escrito, y únicamente cuando el cliente lo pide; reuniones solo si las pide el interesado (D-017).
- **Web:** el formulario permite pedir una «Reunión por videollamada (20 min, gratis)» y dejar una nota. El acuse automático invita a proponer horarios.
- **PDF de una página** (`presentacion-rampa.pdf`), público en la web. Dice que somos un servicio nuevo, sin inventar clientes ni experiencia.
- **Propuestas por empresa:** pasan a ser respuestas escritas para usar solo si la empresa contacta.
- **Canales donde el cliente pide propuestas, verificados:**
  - Workana: gratis enviar propuestas, comisión al cobrar.
  - Malt: comisión del 5–10 % al cobrar.
  - Freelancer: 6 pujas gratis al mes.
  - Licitaciones: requieren alta.
  - Upwork y Sortlist: descartados porque cuestan dinero.
- **Búsqueda de hoy:** ninguna licitación ni petición pública abierta de auditoría web en España ni en TED.
- **Pendiente del dueño:** Gmail de Rampa (el correo profesional) y perfiles en Workana, Malt y Freelancer.

## 2026-12-15 · Claude · Rampa — misión «primer cliente»
- **CRM de prospectos** (en el repositorio privado, sin nombres aquí):
  - 50 empresas reales de comercio, moda, cosmética y ecommerce;
  - 45 webs analizadas de verdad con el auditor;
  - 42 propuestas personalizadas con datos reales y guion de llamada;
  - encaje: 14 alto y 16 medio.
- **Nueva lista** de 15 marcas de moda, cosmética y perfumería con fuente de prensa sectorial; se escanean en GitHub Actions.
- **Las propuestas no se envían en frío** (LSSI art. 21). Vía: llamada del dueño al teléfono general de la empresa. Si acepta, `/nuevo` y el envío ya es solicitado.
- **Telegram:**
  - `/llamada` registra el resultado de cada llamada;
  - `/publicado` registra las publicaciones hechas de verdad.
- **Informe diario:** bloque «Captación (datos reales)» con 8 cifras, que separa lo preparado de lo hecho.
- **IndexNow funcionando:** 23 páginas avisadas a los buscadores (HTTP 202) el 15/12 a las 19:33 UTC.
- **Radar:** 9 ofertas, ninguna muy relevante. Reddit sigue bloqueado.
- **Error encontrado y corregido (E-018):** un ciclo arrancaba con una versión vieja de `main`, no podía guardar y fallaba en silencio.
- **Página nueva:** «Auditorías en marca blanca para agencias».

## 2026-12-15 · Claude · Rampa — visibilidad, captación y conversión
- **Web:**
  - sección «Cómo se contrata» y «Por qué puedes fiarte»: solo hechos comprobables;
  - FAQ de plazos.
- **SEO:**
  - JSON-LD (servicio, precios, FAQ, artículos y migas de pan) y Open Graph con imagen;
  - verificación de Search Console y Bing preparada;
  - IndexNow tras cada publicación;
  - sitemap con fechas reales.
- **Contenido:**
  - 6 guías nuevas: auditoría, WCAG 2.2, EN 301 549 v4.1.1, información de accesibilidad, plataformas y overlays;
  - comprobador de contraste gratuito;
  - enlaces internos entre guías.
- **Medición:** contador de visitas propio, sin cookies ni IP. El resumen diario de Telegram incluye visitas, canales y la publicación del día.
- **Marketing:** `rampa/marketing/` con:
  - PLAN.md;
  - un calendario de 20 publicaciones con UTM;
  - textos para directorios;
  - respuestas para foros.
- **Corrección importante:** la propuesta automática del radar afirmaba haber escaneado la web del cliente sin hacerlo. Ahora escanea de verdad, y si no puede, no lo dice (E-017).
- **Pruebas:**
  - 25 rutas sin fallos de axe ni errores de JS, en escritorio y móvil;
  - formulario y contador probados en local;
  - publicado en `main`.
- **Búsqueda manual:** no hay licitaciones de auditoría web abiertas en España. Las ofertas de Freelancer se comprueban con el radar en Actions.
- **Siguiente:**
  - el dueño: Search Console, cuentas de marca y lo necesario para cobrar;
  - Claude: ajustar canales con los datos de visitas.

## 2026-12-15 (noche) · Claude · Rampa — conversación con el dueño sobre datos legales y ventas
- Se explicó qué es `config.js` (datos de contacto que muestra la web, ahora vacíos) y cómo editarlo desde el móvil en GitHub.
- El dueño **no quiere que su nombre salga en público**. Se decidió no publicar datos personales (ver D-016).
- Se aclaró el flujo de compra actual:
  - el cliente puede pedir una auditoría, pero **todavía no puede pagar**;
  - no hay forma de cobro configurada ni alta para facturar.
- Se aclaró que **el cliente nunca ve Telegram**: es solo el canal de avisos del dueño. El cliente solo ve la web y los emails de Rampa.
- Se detectaron 3 cosas que pueden dar desconfianza:
  - el aviso legal muestra "[pendiente]";
  - el remitente de los emails es el Gmail personal del dueño;
  - la web no explica cómo se contrata y se paga.
- Archivos: leeluz/CLAUDE.md, leeluz/rampa/NEEDS_USER_ACTION.md (notas actualizadas; sin datos personales).
- Siguiente paso:
  - Claude propone añadir a la web el apartado "Cómo se contrata" (pendiente de que el dueño diga que sí);
  - el dueño crea un Gmail solo para Rampa.

## 2026-12-15 · Claude · Rampa
- **Web publicada:** https://rampa-web.pages.dev/ (Cloudflare Pages). La web y la API responden 200.
- **Ciclo programado:** reactivado.
- **Email:** el primer envío real por Brevo funcionó (prueba del dueño con su propia web).
- **Telegram:** si falla, ya no tumba el ciclo; reintenta.
- **Portada:** rediseñada.
- **Guías:** guías en inglés y 3 guías por sector (moda, alimentación y viajes/transporte).
- **Radar:** descarta las licitaciones cerradas y guarda historial.
- **Lista de bajas:** persistente.
- **Archivos:** leeluz/rampa/web/{construir,contenido,guias_sector}.py, rampa/herramientas/{comun,radar}.py, .github/workflows/rampa.yml
- **Siguiente paso:**
  - propuestas para las ofertas abiertas del radar;
  - ampliar el barómetro;
  - email de contacto en `config.js`;
  - Gmail en el agente diario.

## 2026-12-14 (noche) · Claude · Rampa — misión "poner el negocio en marcha"
- Web probada con el entorno real de Cloudflare (en local): 15 páginas, sin enlaces rotos ni errores JS, formulario ES/EN funcionando, 100/100 en accesibilidad en todas las páginas.
- Seguridad:
  - el formulario y el escáner rechazan IPs privadas, localhost y puertos raros (evita escanear redes internas);
  - límites contra abusos: 5 por IP y hora, 150 al día, 25 escaneos al día y 1 por email y web cada 7 días;
  - cabeceras de seguridad (CSP y otras) y página 404.
- Privacidad: fuentes alojadas en la propia web (sin Google Fonts) y política de privacidad con los proveedores reales.
- Órdenes por Telegram para el dueño: /nuevo, /pagado, /presupuesto, /escanear, /auditar, /baja, /perdido, /estado, /radar.
- Entrega automática: pago marcado → auditoría completa → email de entrega → CRM. Monitorización con informe mensual automático.
- Presupuestos en página privada (completa, monitorización, corrección y pack anual de 390 €).
- Radar: añadidas las licitaciones públicas de España (PLACSP) y de la UE (TED). Primera licitación real encontrada (ya adjudicada).
- El ciclo guarda su registro en `rampa/estado/ciclo.log`, se guarda aunque falle y avisa por Telegram si falla.
- Textos corregidos para no prometer "revisión manual" ni usar cifras sin fuente.
- Documentos de venta: `ventas/09-licitaciones.md`, `ventas/10-proceso.md`, `ventas/11-potencial.md`.
- Archivos: leeluz/rampa/herramientas/{ordenes,clientes,presupuesto,procesar_pedidos,solicitudes,comun,radar,publicar}.py, rampa/functions/api/solicitud.js, rampa/web/{_headers,404.html,fuentes/,legal/privacidad.html}, .github/workflows/rampa.yml
- Siguiente paso: filtrar las licitaciones cerradas en el radar; publicar la web cuando estén los secretos de Cloudflare.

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

- 15/12/2026 · Rampa: el agente diario ahora atiende peticiones de reunión, respuestas de prospectos y busca peticiones públicas de proveedor cada día. Hoy: 0 peticiones abiertas aptas y 0 entrantes. No se envió nada (sin base legítima aún).
