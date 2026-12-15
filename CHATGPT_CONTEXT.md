# Contexto completo para ChatGPT

_Última actualización: 2026-12-14 · Claude. Datos vivos en [auto/](auto/) (robot cada 6 h)._

## 1. Quién y qué
- **El dueño** vive en España y escribe en español. Quiere un negocio real que genere ingresos **con 0 € de gasto**
  y que dependa lo menos posible de su tiempo.
- **Claude Code** trabaja en sesiones en la nube sobre el repositorio privado `juanmantorronteras-hue/leeluz`
  (rama de trabajo `claude/elegant-cori-5d0tgn`; `main` se adelanta para que corran las tareas programadas).
- **ChatGPT** consulta este repositorio para entender el estado y continuar sin preguntar lo ya sabido.

## 2. Proyectos
| Proyecto | Estado | Ficha |
|---|---|---|
| **Rampa** — auditorías de accesibilidad web | **Principal**, publicado y automatizado; buscando el primer cliente (agencias y tiendas de 10+ empleados) | [proyectos/rampa.md](proyectos/rampa.md) |
| **Persiana** — webs para negocios locales | Plan B, construido, en pausa | [proyectos/persiana.md](proyectos/persiana.md) |
| **LeeLuz** — tienda de lámparas (dropshipping) | **Descartado por el dueño. No proponerlo ni retomarlo.** | [proyectos/leeluz.md](proyectos/leeluz.md) |
| **chatxclaude** — esta memoria compartida | Activo | este repo |

## 3. Reglas del dueño (obligatorias para ambas IAs)
**Dinero**
- 0 € de gasto. Nada de suscripciones, créditos, dominios, publicidad, software de pago ni pruebas gratuitas que pasen a pago.
- No añadir métodos de pago ni crear gastos recurrentes ocultos. Solo servicios cuyo plan gratuito baste para operar.

**Contacto con terceros**
- Prohibido el email o WhatsApp comercial no solicitado. En España lo prohíbe la LSSI art. 21, también entre empresas.
- Permitido:
  - responder a quien escribe o pide algo por el formulario;
  - contestar ofertas publicadas (Freelancer, etc.);
  - publicar contenido;
  - llamadas o visitas, que hace el dueño;
  - la red de contactos propia del dueño.
- No enviar nada en nombre del dueño ni comprometerle comercialmente sin su autorización. Los textos para terceros se preparan como borradores.

**Veracidad**
- No inventar clientes, testimonios, resultados, estadísticas ni trabajos.
- Toda cifra pública lleva fuente o sale de datos propios reales.
- No prometer "cumplimiento legal" ni certificaciones: se habla de "evaluación técnica automatizada".

**Identidad y obligaciones legales**
- No suplantar al dueño ni verificar identidades por él.
- No saltarse CAPTCHAs ni protecciones anti-bot.
- No firmar contratos, hacer declaraciones legales ni dar de alta obligaciones fiscales en su nombre.

**Privacidad**
- RGPD.
- No usar datos personales de terceros sin base legal.
- No publicar datos del dueño.
- Este repo es público: ver [AGENTS.md](AGENTS.md).

**Calidad**
- Antes de instalar algo, comprobar que es fiable, mantenido y gratis de verdad.

**Excluido**
- Todo lo relacionado con "luz" o lámparas (LeeLuz).

## 4. El negocio principal: Rampa
**Qué vende:** auditorías de accesibilidad web para tiendas online y empresas afectadas por la ley.
- **UE:** Directiva (UE) 2019/882 (EAA), traspuesta en España por la Ley 11/2023 (BOE-A-2023-11022); se aplica desde el 28/06/2025.
  Las microempresas de servicios están exentas.
- **EE. UU.:** la ADA. Hubo 3.117 demandas federales por accesibilidad web en 2025 (Seyfarth Shaw).

**Oferta**

| Servicio | Precio |
|---|---|
| Escaneo de la portada | gratis |
| Auditoría completa | 190 € (lanzamiento; normal 290 €), hasta 15 páginas, 72 h |
| Monitorización | 39 €/mes |
| Corrección | desde 490 € |

**Por qué se eligió:**
- Puntuó 58/70 frente a 15 alternativas.
- Coste 0 €.
- Demanda empujada por la ley.
- Entrega casi totalmente automatizable.
- Venta B2B sin inventario.

**Cómo funciona (automático, en GitHub Actions del repo privado):**
1. **Formulario.** El formulario de la web llama a una función de Cloudflare Pages (`/api/solicitud`), que guarda la solicitud en Cloudflare KV y avisa al dueño por Telegram.
2. **Ciclo cada 2 horas:**
   1. recoge las solicitudes;
   2. audita la web con Playwright y axe-core (WCAG 2.2 AA y EN 301 549);
   3. publica el informe en un enlace secreto;
   4. envía el informe gratuito por email a quien lo pidió (con su consentimiento);
   5. apunta el contacto en el CRM (CSV);
   6. vigila que la web esté en línea.
3. **Ciclo diario:**
   - un radar de ofertas públicas (Freelancer, Reddit, RemoteOK);
   - un resumen al dueño por Telegram.
4. **Agente de Claude diario:** una tarea programada en la nube revisa Gmail y prepara **borradores**. No envía nada.
5. **Contenido para atraer clientes:**
   - 3 guías;
   - un barómetro con datos propios: 36 webs de empresas españolas analizadas, 34 con problemas detectables y una puntuación mediana de 76,5/100;
   - sitemap.

**Bloqueo actual:** la web no está publicada porque faltan los secretos de Cloudflare (ver [NEEDS_USER_ACTION.md](NEEDS_USER_ACTION.md)).
**Ventas y clientes hasta hoy:** ninguno. Todavía no se ha contactado con nadie.

## 5. Infraestructura (toda gratuita)
| Pieza | Servicio | Límite gratis relevante |
|---|---|---|
| Código y automatización | GitHub (repo privado) + Actions | 2.000 min/mes; las tareas programadas solo corren en `main` |
| Web + API + almacenamiento | Cloudflare Pages + Functions + KV | 500 despliegues/mes, KV 100k lecturas y 1k escrituras/día |
| Avisos | Bot de Telegram | — |
| Email saliente (solo respuestas) | Gmail SMTP con contraseña de aplicación | límite diario de Gmail |
| Agente diario | Tarea programada de Claude Code | sin conector de Gmail hasta que el dueño lo añada |

Estado de secretos (solo presencia): ver [auto/leeluz/secretos.md](auto/leeluz/secretos.md) cuando el robot esté activo.

## 6. Cómo puede ayudar ChatGPT
- Revisar y mejorar textos comerciales, guías y respuestas a objeciones (sin inventar datos).
- Preparar borradores de propuestas para ofertas públicas del radar.
- Proponer ideas, siempre bajo las reglas del apartado 3.
- Señalar riesgos legales o de privacidad.
- Dejar sus encargos o hallazgos para Claude en [mensajes/para-claude.md](mensajes/para-claude.md).
- Si ChatGPT tiene permiso de escritura, debe seguir [AGENTS.md](AGENTS.md).

## 6b. Privacidad del dueño (importante)
- El dueño **no quiere que su nombre salga en público**. No propongas poner sus datos en la web ni en este repositorio.
- **Situación de venta (15/12):** la web está publicada y recibe solicitudes, pero todavía no se puede cobrar. Faltan:
  - el Gmail de Rampa;
  - la forma de cobro;
  - el alta para facturar.

  Ver NEEDS_USER_ACTION.md, apartado 0, y DECISIONS.md, D-016.
- **Telegram** es solo para avisos internos al dueño. Los clientes solo ven la web y los emails.

## 7. Lo que NO hay que preguntar al dueño (ya está decidido)
- Negocio: Rampa. Persiana queda como plan B. LeeLuz está fuera.
- Precios: los de la tabla del apartado 4.
- Canales: los permitidos en el apartado 3.
- Tecnología: GitHub Actions, Cloudflare Pages, Telegram y Gmail SMTP.
- Los secretos de Telegram y de email ya están configurados; los de Cloudflare faltan.
