FRASE-VERIFICACION: «El llenado entrega el login del permiso más reciente, no el que se pide — el respaldo web de la cuenta de la revista se decide sin gesto nuevo.»

Dictamen por alternativa

A) Restauración con account_hint — NO IDÓNEA (para hoy).
Técnicamente es la vía correcta y bien dirigida: una autorización nueva que nombre la entrada de la revista es exactamente lo que el mecanismo exige. Pero su costo probable es UNA tarjeta de autorización inicial y la orden de hoy es «no me pidan permisos», así que no puede ejecutarse ya; como alternativa de hoy no es idónea. Sí es idónea como pieza estacionada (ver D).

B) Transferencia de sesión — NO IDÓNEA.
Descartada por evidencia: no existe ninguna sesión viva de esa cuenta en ningún perfil. Es imposible, no solo inconveniente; se mantiene solo para constancia.

C) Diseño compensatorio sin gesto — IDÓNEA CON AJUSTES.
Es la única que respeta la restricción de hoy (cero gesto) y no detiene publicaciones, porque la API está sana y el límite de 30 días no se ha dado en esta cuenta. Ajuste exacto: añadir un disparador de re-escalación explícito en la especificación del guardián —p. ej., que el aviso de escalación se dispare si la API falla *o* si transcurren N días sin una autorización del dueño—, para que «tarea de fondo atada a la próxima autorización» no se degrade indefinidamente en un bloqueo silencioso.

D) C + A estacionada — IDÓNEA.
Combina lo adoptable hoy (C) con la preparación escrita y el perfil listo de A, ejecutable en el primer ingreso que el dueño autorice por cualquier motivo, sin pedirle nada nuevo. No viola la orden de hoy y maximiza la recuperación futura del respaldo.

Alternativa E (no listada)
E) C (ajustada) + A estacionada + registro de contingencia activa. Adoptar C con el ajuste de re-escalación de arriba, dejar A preparada, y añadir un runbook mínimo que documente: qué hacer si la API cae antes de que llegue la autorización (encolar con slot ABIERTO, aviso al dueño) y quién lo ejecuta. Costo: bajo — solo redacción y estacionamiento, sin tarjeta ni gesto. Riesgo: bajo, el de introducir un procedimiento más que mantener; no añade superficie técnica. ¿Requiere gesto del dueño? No hoy; el runbook se activa con la primera autorización que él haga por cualquier motivo. Es esencialmente D con la contingencia documentada, así que su valor real es modesto.

Recomendación
Adoptar hoy D (C + A estacionada), incorporando el ajuste de re-escalación de C. Es lo único que respeta la orden de hoy sin gesto, no toca la API sana, y deja la restauración web lista para el primer permiso que el dueño autorice. Si se quiere blindar la contingencia, añadir el runbook de E a costo casi nulo.
Confianza: 88/100. Alta porque el expediente es explícito sobre la restricción y sobre la salud de la API; no sube a 95 porque el ajuste de re-escalación y el umbral de días son decisión de política que el expediente no fija.

Chat: (enlace de sesión omitido en la copia del repo público por la compuerta de saneado)
