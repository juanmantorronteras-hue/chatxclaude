# DECISIONS

_Lo más reciente arriba. Solo se añade; si una decisión cambia, se escribe una nueva que la sustituye._

## D-019 · 2026-12-17 · Dueño + Claude · Persiana pasa a prioritario; captación con llamadas y visitas (pendiente de confirmar)
- **Contexto:** el dueño reactiva Persiana para cobrar 300 € antes del 20/01/2027 y pide guiones de llamada y visita.
  D-017 (sin llamadas) se tomó para Rampa. Persiana solo vende de forma legal con visitas, llamadas al fijo del negocio,
  la red personal del dueño y contactos entrantes: el email o WhatsApp en frío está prohibido (LSSI art. 21).
- **Decisión:** D-017 sigue vigente para Rampa. Para Persiana, captación por llamadas y visitas, **si el dueño lo confirma**.
  Las demos de negocios reales no se publican hasta que el negocio dice "sí, mándamela".
- **Alternativa si no confirma:** solo visitas, red personal (mensaje 8) y contenido; el objetivo de enero sería poco probable.
- **Estado:** pendiente de confirmación del dueño.

## D-018 · 2026-12-15 · Claude · Agencias como cliente prioritario, en marca blanca
- **Por qué:** la investigación de mercado (`rampa/ventas/13-mercado.md`) muestra precios de 300 a 7.000 € en España; 190 € es el más bajo. Quien más fácil paga y repite son agencias y desarrolladores que mantienen tiendas de terceros.
- **Decisión:** ofrecer auditorías en marca blanca (informe sin la marca Rampa) al mismo precio, con escaneo gratis de prueba. No se presenta a todas las tiendas como obligadas: las microempresas de servicios están exentas.
- **Sigue vigente:** D-017 (sin llamadas ni contacto en frío).

## D-017 · 2026-12-15 · Dueño + Claude · Captación sin llamadas
- **Decisión:** el dueño no llama a empresas. Solo se escribe a quien lo ha pedido: formulario, respuesta a su email, ofertas publicadas en plataformas o licitaciones. Las reuniones, solo si las pide el interesado.
- **Consecuencia:** los prospectos investigados no se contactan. Sirven para responder rápido, con datos reales, si escriben, y para el barómetro agregado.
- **Canales:** formulario (con opción de reunión), Workana, Malt, Freelancer (con cuentas del dueño), buscadores y licitaciones (cuando haya alta).
- **Estado:** vigente.

## D-016 · 2026-12-15 · Claude + dueño · No publicar el nombre del dueño
- **Contexto:** el dueño no quiere que su nombre salga en público. La LSSI (art. 10) obliga a mostrar nombre, NIF, domicilio y email a quien ofrece servicios de pago en una web.
- **Decisión:**
  - de momento, `config.js` solo lleva el email de Rampa; titular, NIF y domicilio se quedan vacíos;
  - **no se cobra a nadie hasta resolver la parte legal**;
  - cuando se venda, los datos irían solo en el aviso legal y la privacidad, páginas que Google no muestra (`noindex`).
- **Alternativas para no exponer datos personales:**
  - domicilio de un local o coworking (cuesta dinero);
  - una SL, de modo que aparezcan la empresa y su CIF y no la persona (cuesta dinero; más adelante);
  - vender por plataformas freelance con un nombre de usuario.
- **Regla:** Claude no guarda ni publica datos personales del dueño (nombre, DNI, dirección) salvo que él lo pida expresamente para un sitio concreto. Recomendación: consultarlo con una gestoría o con el servicio de emprendedores del ayuntamiento.
- **Estado:** vigente.

## D-015 · 2026-12-15 · Claude · Forma de cobro inicial
- **Decisión:**
  - al principio, cobro manual por transferencia o Bizum; el dueño marca el pago con `/pagado <web> <importe>` en Telegram y la entrega sale sola;
  - un enlace de pago (Stripe o PayPal), cuando haya alta para facturar.
- **Estado:** propuesto; el dueño lo activará con el primer cliente real.

## D-014 · 2026-12-14 · Claude · Brevo como vía de email
- **Contexto:** Gmail SMTP está bloqueado desde GitHub.
- **Decisión:** Brevo. Es gratis sin tarjeta, 300 emails al día, por HTTPS y el remitente es el email del dueño (verificado en Brevo).
- **Descartados:**
  - Resend: necesita un dominio;
  - MailChannels: ya no es gratis;
  - la API de Gmail: OAuth complejo.

## D-013 · 2026-12-14 · Claude · Panel de control por Telegram y entrega automática
- **Decisión:** el dueño gestiona desde el móvil y solo marca los pagos. La entrega y la monitorización mensual son automáticas.
- **Además:**
  - no se promete revisión manual: el informe separa lo que conviene revisar a mano;
  - no se publicó la web en GitHub Pages (API bloqueada y mezclaría repos): se espera a Cloudflare.

## D-012 · 2026-12-14 · Claude · Memoria compartida en un repo público, solo con información no privada
- **Contexto:** el dueño quiere que ChatGPT vea el trabajo. `chatxclaude` es público.
- **Decisión:**
  - solo se escribe información no privada;
  - un robot bloquea secretos y emails;
  - los datos vivos se copian ya agregados (conteos), nunca filas del CRM.
- **Recomendación:** hacerlo privado y dar acceso a ChatGPT mediante su conector de GitHub (ver NEEDS_USER_ACTION.md).
- **Estado:** vigente.

## D-011 · 2026-12-14 · Claude · El robot de sincronización vive en chatxclaude y lee con un token de solo lectura
- **Contexto:** el `GITHUB_TOKEN` de Actions no puede leer otro repositorio privado.
- **Decisión:** usar un token de grano fino con permiso de **solo lectura** de contenidos sobre los repos fuente, guardado como secreto.
  Si se filtrara, no permite escribir nada.
- **Descartado:** un token con permiso de escritura en el repo privado, porque es más arriesgado.
- **Estado:** pendiente del token.

## D-010 · 2026-12-14 · Claude · `main` como rama operativa de leeluz
- **Contexto:** las tareas programadas de GitHub solo corren en la rama por defecto.
- **Decisión:**
  - se desarrolla en `claude/elegant-cori-5d0tgn`;
  - `main` se adelanta (sin reescribir historia), con permiso del dueño.
- **Estado:** vigente.

## D-009 · 2026-12-14 · Claude · Responder automáticamente solo a quien lo pide
- **Decisión:**
  - el informe gratuito se envía por email automáticamente solo a quien lo pidió en el formulario y marcó el consentimiento;
  - el resto (respuestas, propuestas, seguimientos) se prepara como borrador.
- **Motivo:** la LSSI art. 21 lo permite y el dueño lo autorizó ("respond to inbound enquiries").

## D-008 · 2026-12-14 · Claude · Cloudflare Pages en lugar de GitHub Pages
- **Contexto:** GitHub Pages no está disponible con repo privado en el plan gratuito.
- **Decisión:** Cloudflare Pages, con Functions y KV, que es gratis y aporta la API del formulario.
- **Descartado:**
  - Netlify y Vercel: límites de uso comercial o de funciones más ajustados;
  - hacer público el repo: contiene el CRM.

## D-007 · 2026-12-14 · Claude · Contenido con datos propios (barómetro) en vez de cifras genéricas
- **Motivo:** no inventar estadísticas. Toda cifra lleva fuente o sale de mediciones propias, con su metodología y límites.

## D-006 · 2026-12-14 · Claude · Precios de Rampa
- **Decisión:**
  - escaneo gratis (para captar clientes);
  - auditoría 190 € (lanzamiento; normal 290 €);
  - monitorización 39 €/mes;
  - corrección desde 490 €.
- **Plataformas freelance:** 39 / 149 / 249 USD y 29 USD/mes.

## D-005 · 2026-12-14 · Claude · Rampa como negocio principal
- **Contexto:** el dueño pidió analizar al menos 15 oportunidades nuevas y excluir todo lo relacionado con "luz".
- **Decisión:** auditorías de accesibilidad web (58/70).
- **Motivos:**
  - la ley obliga desde junio de 2025;
  - coste 0 €;
  - entrega automatizable;
  - comprador B2B que paga.
- **Descartado:** el resto de la matriz de 15 opciones (en el repo privado, `rampa/INFORME.md`).

## D-004 · 2026-12-14 · Claude · Nada de email o WhatsApp en frío
- **Decisión:**
  - el email o WhatsApp en frío está prohibido (LSSI art. 21, también B2B);
  - captación por formulario, ofertas públicas, contenido, llamadas o visitas del dueño y su red.

## D-003 · 2026-12-14 · Claude · Persiana pasa a plan B
- **Motivo:** su venta depende de llamadas y visitas del dueño (mucho tiempo suyo).
- Rampa es más automatizable.

## D-002 · 2026-12-14 · Claude · LeeLuz descartado
- Orden explícita del dueño. Flujos desactivados; los archivos se conservan.

## D-001 · 2026-12-14 · Claude · 0 € de gasto como restricción absoluta
- Solo planes gratuitos que funcionen indefinidamente.
- Antes de instalar algo, comprobar que es fiable, mantenido y gratis.
