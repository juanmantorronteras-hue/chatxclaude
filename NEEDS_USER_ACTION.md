# NEEDS_USER_ACTION — lo único que tiene que hacer el dueño

_Ordenado por impacto. Al hacerlo, márcalo con ✅ (o díselo a Claude o a ChatGPT y lo marcarán ellos)._

## 00. Persiana: para cobrar 300 € antes del 20/01/2027 (prioritario desde el 17/12)
1. **Gmail solo para Persiana** (gratis, 5 min): dáselo a Claude o ponlo en `persiana/web/config.js` (repo leeluz). Sin él, nadie puede escribir desde la web y no se pueden enviar demos.
2. **Confirmar si harás llamadas y visitas para Persiana** y en qué ciudad vives (1 min). Ver D-019.
3. **Cita con una gestoría o con el servicio de emprendedores del ayuntamiento** esta semana: alta, IVA y facturas. Sin alta no se cobra (D-016).
4. **Publicar la web** (1 clic, tras el punto 1): GitHub → Actions → "Persiana - publicar web" → Run workflow.
5. **Del 18 al 23/12:** llamar a los 10 negocios prioritarios con el guion `persiana/ventas/08-top10-y-guiones-por-sector.md`.

## 0. Para poder vender (en este orden)
1. **Gmail solo para Rampa** (gratis, 5 min). Ponerlo como `email` en `rampa/web/config.js` (repo leeluz) y como remitente en Brevo y en el secreto `EMAIL_REMITENTE`. Así el nombre del dueño no aparece en los emails.
2. **Forma de cobro:** de momento, transferencia o Bizum, y marcar el pago con `/pagado` en Telegram. Un enlace de pago, más adelante.
3. **Alta para facturar** (normalmente autónomo) cuando haya un primer cliente real. Preguntar antes a una gestoría o al servicio de emprendedores del ayuntamiento (suele ser gratis).
4. Con el alta, completar titular, NIF y domicilio en el aviso legal, o usar una de las alternativas de D-016.

## 1. Publicar la web de Rampa ✅ (hecho el 15/12) · ~5 min · gratis · DESBLOQUEA LAS VENTAS
1. Crea una cuenta gratuita en cloudflare.com. No hace falta tarjeta.
2. Crea un token: My Profile → API Tokens → Create Token → Custom.
   - Permisos: *Account · Cloudflare Pages · Edit* y *Account · Workers KV Storage · Edit*.
3. Copia también tu **Account ID**: aparece en la página principal del panel.
4. En GitHub, en el repo **leeluz**: Settings → Secrets and variables → Actions → New repository secret.
   - Crea `CLOUDFLARE_API_TOKEN` con el token.
   - Crea `CLOUDFLARE_ACCOUNT_ID` con el Account ID.

Resultado: en el siguiente ciclo (≤ 2 h) la web se publica sola y el formulario empieza a recibir solicitudes.

## 1b. Email automático a clientes · ~5 min · gratis
Gmail no deja enviar desde los servidores de GitHub. Hay que crear una cuenta gratuita de Brevo (brevo.com, sin tarjeta, 300 emails/día):
1. Regístrate con el mismo Gmail que usas como remitente y verifícalo como "sender" (Senders & IP → Senders).
2. SMTP & API → API Keys → Generate a new API key.
3. En GitHub, en el repo leeluz, crea el secreto `BREVO_API_KEY` con esa clave.

Mientras tanto, cada email que no se pueda enviar te llega por Telegram para que lo reenvíes tú.

## 1c. Permitir a Claude adelantar `main` en leeluz
Lo nuevo (órdenes por Telegram, entregas, Brevo, licitaciones) está en la rama de trabajo. Las tareas programadas solo usan `main`.
Basta con aprobarlo cuando Claude lo pida.

## 2. Activar la sincronización automática de esta memoria · ~3 min · gratis
1. GitHub → Settings (de tu cuenta) → Developer settings → Fine-grained tokens → Generate new token.
   - Repository access: *Only select repositories* → **leeluz**.
   - Permissions → Repository → **Contents: Read-only** y (opcional, para ver las ejecuciones) **Actions: Read-only**. Nada más.
   - Caducidad: la que prefieras. Cuando caduque, el robot lo avisará en `auto/estado-sync.md`.
2. En el repo **chatxclaude**: Settings → Secrets and variables → Actions → New repository secret.
   - Nombre: `SYNC_READ_TOKEN`. Valor: el token.

Resultado: cada 6 h, `auto/` se rellena con el estado real (sin datos privados).

## 3. Privacidad de este repositorio · decisión tuya
`chatxclaude` es **público**. No contiene secretos ni datos de clientes, pero sí tu estrategia de negocio.
- Recomendado: Settings → General → Danger Zone → *Change visibility → Private*.
- Después, en ChatGPT: Ajustes → Conectores (o "Apps") → GitHub → autoriza el repo `chatxclaude`. Así ChatGPT lo lee siendo privado.
- Si lo dejas público, ChatGPT también puede leerlo por la URL. Todo sigue funcionando igual.

## 4. Gmail para el agente diario de Claude · ~1 min
En claude.ai → Code → Rutinas → "Rampa · agente diario" → añade el conector de Gmail.
Sin esto, el agente deja su resumen en un archivo en lugar de en borradores de Gmail.

## 5. Datos del aviso legal de Rampa · ~2 min
En el repo leeluz, edita `rampa/web/config.js` con tu email de contacto, titular, NIF y domicilio. La ley española exige que la web identifique al titular.
**No lo pegues en ningún chat ni en este repo público.**

## 6. (Cuando quieras) Perfiles en plataformas freelance
Los textos están listos en `rampa/ventas/02-perfiles.md` (repo leeluz). Registrarse requiere tu identidad, así que solo puedes hacerlo tú.
