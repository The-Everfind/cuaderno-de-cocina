# Procedimiento probado primero — la ruta que ya funcionó es la ruta por defecto

Antes de ejecutar cualquier tarea recurrente, se busca en el registro el procedimiento que ya demostró funcionar para esa tarea — con su fecha y su evidencia — y ese procedimiento es la ruta por defecto: no se improvisa otra mientras la probada esté disponible — p. ej. «¿cómo entramos la última vez que esto funcionó?» o «esto ya lo hicimos ayer, ¿por qué hoy se hace distinto?». NO usar para tareas nuevas sin precedente (ahí rige el método del encargo) ni para elegir entre rutas por costo (rige `token_efficient_flow`).

## La regla (orden de Sergio, 2026-11-29)

Toda tarea que ya se hizo bien tiene un **procedimiento probado**: la secuencia exacta que funcionó, sus precondiciones y su verificación. Ese procedimiento manda. Improvisar una ruta nueva cuando existe una probada desperdicia tokens, tiempo y — como en el precedente fundacional — puede romper lo que funcionaba. Y todo procedimiento que funciona queda **agregado a las skills** en el mismo acto, con tres controles: optimización de tokens, cero redundancia con instrucciones anteriores y cero duplicados o contradicciones.

## Procedimiento

1. **Consulta el precedente antes de ejecutar.** En toda tarea recurrente, el paso cero es buscar en las skills, los documentos canónicos y la memoria: ¿cuál fue la última ruta que funcionó, cuándo y con qué evidencia? Esa ruta abre el trabajo. Si no hay precedente registrado, se dice «sin precedente» y se procede con el método del encargo.
2. **Las precondiciones son parte del procedimiento.** Un procedimiento probado incluye su estado previo (sesión viva, archivo en su sitio, cuenta correcta). Se verifica la precondición primero; si murió, se restaura **una vez** por la ruta de restauración documentada y se vuelve a reutilizar — nunca se paga el paso caro (ingreso, configuración, caza) por tarea cuando el procedimiento probado lo pagaba una sola vez.
3. **Si la ruta probada está bloqueada, se trabaja el bloqueo, no una invención paralela.** Se restaura la precondición o entra el plan de contingencia ya documentado; una ruta improvisada solo nace cuando la probada y sus contingencias están agotadas, y queda marcada como improvisada hasta que demuestre funcionar.
4. **Lo que funciona se asienta en el mismo acto.** Cuando una ruta funciona por primera vez — o un rodeo resulta — se registra en la skill o el documento que gobierna la tarea: lista compacta (precondición → pasos → verificación), el precedente (fecha, tarea, evidencia) y la ruta que reemplaza. La ruta reemplazada queda marcada como superada **en su mismo sitio** (regla de reemplazo: una sola versión vigente por regla); jamás quedan dos rutas vigentes como iguales para la misma tarea.
5. **Dos fallos seguidos de una ruta = vuelta a la probada.** La ruta que falla dos veces en el mismo encargo se abandona por la probada o su contingencia documentada, y el fallo con su causa queda anotado junto al procedimiento, para que la próxima corrida no pague el mismo descubrimiento. (La regla de reintentos y el ritmo anti-límite rigen desde sus fuentes; aquí no se reimprimen.)
6. **Compuerta antiduplicación — antes de escribir, buscar.** Ningún procedimiento entra a una skill sin buscar primero la misma regla en las skills y documentos vigentes: una sola casa por regla; si ya vive en otra skill, se enlaza, no se copia; si contradice una instrucción anterior, se reconcilia en el mismo acto y la versión superada se retira de su sitio. El registro es una lista de pasos verificable, no una narración: la optimización de tokens también aplica al texto de las skills.
7. **El cierre declara el procedimiento.** Todo encargo recurrente cierra nombrando: procedimiento usado y su precedente, procedimiento nuevo asentado (dónde) y ruta superada (cuál), si las hubo.

**Regla asentada — sitios multicuenta (2026-11-29):** en sitios multicuenta, la sesión de cada cuenta vive en su perfil y se reutiliza; si muere, se restaura **una vez** vía 1Password dentro de ese perfil (rige el flujo de ingreso de 1Password) y se sigue reutilizando. Ninguna tarea paga un ingreso nuevo mientras exista una sesión viva en su perfil, y ningún relleno se envía sin leer el campo de correo tras el relleno.
## Precedente fundacional — Buffer, 2026-11-29 (verificado)

- **Procedimiento probado:** entrar a Buffer **sobre la sesión viva del perfil de navegador de la cuenta** y publicar directo. Evidencia: G50 publicada 09:34 PT y Samsung ×4 entre 09:36 y 09:43 PT — cero ingresos, cero tarjetas.
- **Ruta improvisada que falló:** ventanas nuevas con la sesión muerta + relleno de credenciales en dominio multicuenta: el relleno resolvió **siempre** a la cuenta equivocada (Auto Buyer's Pulse) — formulario vacío, correo escrito a mano, solo contraseña, entrada seleccionada en la tarjeta —; las compuertas de cuenta detuvieron toda publicación (correcto) y el corte de las 11:00 quedó bloqueado. La cuenta personal solo entró con el correo a mano y la entrada personal seleccionada expresamente.
- **Resultado:** la regla de sesión por perfil quedó asentada en el cuerpo normativo de esta skill («Regla asentada — sitios multicuenta»).

## Límites

- No reemplaza a `solucion_permanente_fallas_ia` (qué pasa cuando una IA falla: esta skill es el lado positivo — canonizar lo que funciona), ni a `token_efficient_flow` (elegir la ruta más barata entre las que cumplen el listón: esta skill fija cuál es la ruta por defecto), ni a `provider_quota_contingency_ladder` (cuotas de proveedor).
- Cuando un procedimiento asentado cambia lo que ejecuta un trabajo programado, la propagación a los cuerpos la hace `scheduled_job_rule_sync`; esta skill no duplica ese mecanismo.
- Un procedimiento probado no baja ningún listón: si la ruta que «funciona» salta una compuerta vigente, no es procedimiento probado — es una falla con suerte, y rige `solucion_permanente_fallas_ia`.
