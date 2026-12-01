# Auditoría de bloqueo — Sesión web de respaldo de la cuenta TBP en Buffer (2026-12-01)

FRASE-VERIFICACION: El llenado entrega el login del permiso más reciente, no el que se pide — el respaldo web de la cuenta de la revista se decide sin gesto nuevo.

## El bloqueo, probado con evidencia

El llenado asistido de credenciales entrega SIEMPRE el login cuyo permiso fue autorizado más recientemente por el dueño, no el que el agente pide. Pruebas de hoy:

1. Cinco resoluciones seguidas a la cuenta ABP mientras el permiso vigente era el de ABP.
2. Al autorizar el dueño el login de la cuenta personal (02:19 PT), el llenado siguiente entró a la personal a la primera (02:21 PT).
3. El intento de restauración del perfil «Buffer TBP» con el permiso guardado (02:55 PT) resolvió otra vez a la personal, y la puerta de cuenta lo detuvo antes de publicar nada.

Consecuencia: el perfil de navegador «Buffer TBP» no puede recuperar su sesión propia (la de la cuenta de la revista) sin una autorización NUEVA que nombre esa entrada.

Verificado además en el registro de permisos: los permisos de llenado son por dominio y de solo lectura para el agente — ningún interruptor cambia qué login se entrega.

## Impacto acotado

La cuenta de la revista publica por API (verificado de punta a punta, con foto y primer comentario). La sesión web es solo su respaldo. El bloqueo no detiene ninguna publicación hoy; degrada la contingencia.

## Restricciones del dueño (no votables)

- Intervención única inicial: aceptada como diseño en general.
- Orden de HOY: «no me pidan permisos» — ninguna alternativa que hoy requiera pedirle una autorización nueva puede ejecutarse ya; puede quedar preparada y estacionada.
- El dueño está fuera del flujo: solo se le escala si ninguna alternativa resulta idónea.

## Alternativas a dictaminar

**A) Restauración con account_hint.** Correr el ingreso por el agente de login del navegador fijando como pista la cuenta de la revista, para que el servicio pida/seleccione esa entrada. Costo probable: UNA tarjeta de autorización inicial nombrando ese login. Por la orden de hoy, su ejecución quedaría estacionada hasta que el dueño la nombre o la autorice.

**B) Transferencia de sesión.** Copiar una sesión viva de la cuenta desde otro perfil. Descartada por evidencia: no existe ninguna sesión viva de esa cuenta en ningún perfil. Se lista para constancia.

**C) Diseño compensatorio sin gesto.** La especificación del guardián redefine el respaldo web de esta cuenta: si su API cae, la pieza queda encolada con el slot ABIERTO y escalación por aviso (sin sesión web), y la restauración web queda como tarea de fondo atada a la próxima autorización que el dueño haga por cualquier motivo. Riesgo: baja la resiliencia del respaldo de una cuenta; su API está sana y su límite de 30 días no se ha dado en esta cuenta.

**D) C + A estacionada.** Adoptar C ya y dejar A preparada (instrucción escrita, perfil listo) para ejecutarse en el primer momento en que el dueño autorice cualquier ingreso, sin pedirle nada nuevo.

## Lo que se pide a cada IA

1. Cita primero la FRASE-VERIFICACION, literal.
2. Dictamen por alternativa — A, B, C y D — cada una: IDÓNEA · IDÓNEA CON AJUSTES · NO IDÓNEA, con motivos en una o dos líneas. Si es CON AJUSTES, nombra el ajuste exacto.
3. Si ves una alternativa E que no está listada, plantéala con su costo, su riesgo y si requiere gesto del dueño.
4. Cierra con UNA recomendación: cuál adoptar hoy, y tu confianza 0-100.
