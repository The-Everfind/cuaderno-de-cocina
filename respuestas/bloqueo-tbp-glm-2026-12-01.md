Vía: web chat.z.ai (la API dio 429/1305 en su único intento; modelo GLM-5.3-Flash en web)

FRASE-VERIFICACION: «El llenado entrega el login del permiso más reciente, no el que se pide — el respaldo web de la cuenta de la revista se decide sin gesto nuevo.»

Dictamen por alternativa

A) Restauración con account_hint — NO IDÓNEA (hoy, aislada). El mecanismo es correcto y es la única vía real de recuperar la sesión propia, pero su costo es una tarjeta de autorización que la orden de HOY prohíbe pedir; y aun estacionada, por sí sola no define ningún comportamiento interín si la API cae. Su valor solo se realiza integrada en D.

B) Transferencia de sesión — NO IDÓNEA. Imposible por evidencia: no existe ninguna sesión viva de esa cuenta en ningún perfil que copiar. Cerrada, para constancia.

C) Diseño compensatorio sin gesto — IDÓNEA CON AJUSTES. El núcleo (encolar con slot ABIERTO + escalación por aviso) es ejecutable hoy sin gesto y no toca ninguna publicación, porque el API está sano. Ajuste exacto: el disparador «próxima autorización por cualquier motivo» contradice la evidencia — el llenado entregará el login recién autorizado, no el de la revista, y la restauración fallaría en silencio una y otra vez. La tarea de fondo debe dispararse solo con autorizaciones que nombren el login de la revista, y ser silenciosa e idempotente: si el llenado resuelve a otro login, la puerta detiene, se registra y se espera — nunca presentar tarjeta por iniciativa del agente.

D) C + A estacionada — IDÓNEA CON AJUSTES. Es la única que cubre hoy (compensación de C) y mañana (restauración real vía A) sin solicitud nueva. Ajuste exacto: precisar el disparador de ejecución de A — «primer ingreso que el dueño inicie por sí mismo en el dominio Buffer», no «cualquier autorización»; ejecutar solo si el hint resuelve a la entrada de la revista y la tarjeta la presenta el servicio dentro del flujo que el dueño abrió, nunca como gesto iniciado por el agente. Aplica también la corrección de disparador de C.

Alternativa E
E) Ventana acotada con escalación consolidada (C/D + reloj). Sumar al diseño compensatorio un umbral duro: si a los 7 días el respaldo sigue sin restaurarse, o si el API muestra cualquier señal de degradación antes del límite de 30 días, se escala UNA solicitud consolidada al dueño con todas las tarjetas estacionadas (A incluida) para resolverlas en una sola intervención.
Costo: bajo — monitor de salud del API, contador de días y regla de escalación.
Riesgo: bajo — convierte una degradación de duración indefinida en una ventana máxima visible y acotada.
Gesto del dueño: ninguno hoy; uno, único y consolidado, solo si se cruza el umbral (si antes el dueño inicia un ingreso al dominio por su cuenta, A se ejecuta sola y la escalación queda sin efecto).

Recomendación
Adoptar HOY D, con sus dos ajustes (disparador preciso en A; restauración de fondo silenciosa e idempotente en C), y montar encima el umbral de E para acotar la ventana. Confianza: 88/100. El descuento: el comportamiento del hint al momento de ejecutarse no está probado en la evidencia de hoy (solo lo está el bloqueo del llenado), y la fecha del próximo ingreso espontáneo del dueño al dominio es incontrolable — de ahí el valor del reloj de E.

Chat: (enlace de sesión omitido en la copia del repo público por la compuerta de saneado)
Constancia API: único intento por API (glm-4.7-flash) devolvió HTTP 429, código 1305, servicio temporalmente sobrecargado; sin reintento, cobertura por web según el encargo.
