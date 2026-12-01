FRASE-VERIFICACION: El llenado entrega el login del permiso más reciente, no el que se pide — el respaldo web de la cuenta de la revista se decide sin gesto nuevo.

Antes del dictamen hay una falla de lógica en el expediente. Afecta a C y a D.
Según la propia evidencia, el llenado entrega el login del permiso autorizado más recientemente. C y D atan la restauración a "la próxima autorización que el dueño haga por cualquier motivo". Si esa autorización nombra otra entrada, por ejemplo la personal, el llenado entregará la personal. La puerta de cuenta detendrá el intento, igual que a las 02:55. El disparador "cualquier ingreso" falla por diseño. Hay un segundo problema: reutilizar una autorización dada para otro fin para entrar a otra cuenta excede lo que el dueño consintió.

A) Restauración con account_hint: NO IDÓNEA para hoy, IDÓNEA estacionada.
Requiere una tarjeta nueva, y la orden de hoy la prohíbe. Hay además una duda técnica sin probar. El hint actúa sobre el selector del servicio, pero el llenado decide qué credencial entrega. Lo que resuelve el bloqueo es la tarjeta que nombra el login TBP, y el hint por sí mismo no lo resuelve. Ajuste para cuando se ejecute: verificar que la credencial entregada sea la de TBP antes de cualquier acción, con la puerta de cuenta activa.

B) Transferencia de sesión: NO IDÓNEA.
No existe ninguna sesión viva de esa cuenta en ningún perfil. Copiar cookies entre perfiles añade riesgo de seguridad sin respaldo de evidencia.

C) Diseño compensatorio sin gesto: IDÓNEA CON AJUSTES.
Cumple la orden de hoy y el impacto real es bajo, porque la API está verificada de punta a punta.
Ajuste 1: el disparador de restauración pasa de "cualquier autorización" a "una autorización que nombre la entrada de login de TBP".
Ajuste 2: definir el umbral de caída de la API con número de fallos o tiempo, y fijar que el aviso de escalación sea informativo, sin pedir permisos.
Ajuste 3: aclarar el "límite de 30 días". Si es una expiración de token que exige reautorizar, ese evento será un gesto natural del dueño y conviene preparar ahí la tarjeta TBP. No tengo datos para confirmar qué es ese límite.

D) C + A estacionada: IDÓNEA CON AJUSTES.
Es la estructura correcta, con el mismo defecto de disparador.
Ajuste exacto: reemplazar "en el primer momento en que el dueño autorice cualquier ingreso" por "cuando el dueño autorice la entrada de login de TBP". Sumar la alternativa E como vía para llegar a ese momento.

E) Petición agendada en la auditoría semanal (alternativa nueva).
Incluir la tarjeta del login TBP como un punto dentro de la auditoría del próximo lunes, junto a los demás temas. Hoy no se pide nada.
Costo: una tarjeta, en una sesión que el dueño ya tiene agendada.
Riesgo: unos 6 días con el respaldo degradado, hasta el lunes 7 de diciembre. El riesgo es bajo con la API sana.
Gesto del dueño: sí, pero agendado y fuera de hoy, así que respeta la orden "no me pidan permisos" en su letra y en su intención. Sin esta vía, D depende de que el dueño autorice por casualidad la entrada exacta, y eso es improbable.

Recomendación para hoy: adoptar D con el ajuste del disparador y con E como vía de cierre. Es decir: C activa ya, A preparada y estacionada, y la tarjeta TBP en la agenda del lunes.
Confianza: 75 de 100. Resto puntos por dos motivos. No pude verificar la mecánica interna del llenado ni del account_hint fuera de este expediente. Tres pruebas son consistentes con la hipótesis del "permiso más reciente", pero también con otras, como "último login usado en el dominio". Una cuarta prueba controlada, sin publicar nada, subiría la confianza.

Chat: (enlace de sesión omitido en la copia del repo público por la compuerta de saneado) (sesión dejada abierta, nunca cerrada)
