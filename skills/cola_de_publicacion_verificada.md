# Cola de publicación verificada — ninguna pieza sale sin verificación independiente

Toda pieza de una serie autorizada entra a la cola de Buffer con una demora de verificación: un gancho despierta a un agente DISTINTO del productor, que corre `verificar_kit.py` sobre el kit y retira la pieza de la cola si algo falla, antes de que salga — p. ej. al cerrar el kit de un slot o «¿quién verificó esta pieza antes de que saliera?». NO usar para autorizar ni para publicar (rige `social_publishing_standing_authorization`) ni para juzgar el contenido (rige `arbitro_universal`): esta skill hace cumplir el juicio en el momento de la salida, con un verificador que no produjo la pieza.

## La regla (diseño del arbitraje del board, adoptado por Sergio el 2026-11-29 al adoptar la compuerta v2)

Ninguna pieza sale de la cola sin una verificación mecánica ejecutada por un agente distinto de quien la produjo. La verificación que invoca el propio productor es disciplina con herramienta; la de esta skill corre por gancho, sin decisión del productor. (Procedencia según el ajuste 17: propuesta del arbitraje, ratificada por la adopción de Sergio.)

## Pasos

1. **Entrada con demora**: la pieza se programa en Buffer con una ventana de demora suficiente para verificar antes de su hora; la demora es de verificación, no de descanso de cuenta.
2. **Gancho verificador**: al entrar la pieza, un gancho despierta a un agente distinto del productor — nunca el mismo agente ni su subagente directo.
3. **Verificación mecánica**: el agente corre `verificar_kit.py` contra el kit certificado de la pieza (comprobaciones numeradas, incluida LA LLAVE y TEXTO-17 donde apliquen).
4. **Dictamen conforme (ajuste 12)**: `dictamen.md` lo escribe el script de la llamada al juez, desde la respuesta cruda, con modelo, hora y hash; `verificar_kit.py` rechaza todo dictamen que no los tenga — el productor no redacta ni transcribe dictámenes.
5. **Si falla**: la pieza se retira de la cola y vuelve a producción con la causa asentada; no sale «por esta vez» ni con aprobación por defecto.
6. **Si pasa**: la pieza queda liberada para su hora; el resultado de la verificación queda registrado con el kit.

## Cierre del slot — doble permalink del paquete completo (board, 2026-11-30)

La regla «publica» es un paquete (página + amplificación del perfil, mezcla 50/50); el cierre del slot se rige aparte de la verificación previa de la pieza:

- **Ningún slot se cierra sin DOS permalinks verificados**: el de la página y el del perfil. Permalink verificado = existe, responde accesible (HTTP 200), su ruta es la del destino correcto (página ≠ perfil; dos URLs iguales no cierran nada) y corresponde a la MISMA noticia, slot y fecha.
- **Cierre por defecto = ABIERTO**: el cierre se gana con evidencia externa de cada salida, nunca con el reporte de ejecución del que publicó; estar en la cola de Buffer no equivale a publicado. Quien publica no certifica su propio cierre.
- **Guardián de ausencia**: a los 15 minutos de la hora del slot revisa lo que DEBIÓ ocurrir; si falta un permalink, el slot sigue abierto y escala en minutos. Con latido: si el guardián no corre, el slot sigue abierto — un guardián caído no es un día sin problemas.
- **Registro por slot**: una fila por noticia (hora pactada, permalink página, permalink perfil, estado calculado, nunca a mano); las evidencias fallidas no se borran.

Procedencia: falla del 2026-11-30 (la página publicó a la hora; la amplificación del perfil no salió en todo el día y la detectó Sergio, no el sistema — causa raíz convergente del board: el cierre trataba el paquete como evento simple y no como transacción completa; al reactivarse el 50/50 el 2026-11-26 la regla cambió y la lógica del guardián quedó de un solo destino). Revisión del board el 2026-11-30: ChatGPT PASA, Perplexity PASA CON AJUSTES, Gemini PASA — convergencia asentada por Jarvis el mismo día.

## Estado del mecanismo

Norma vigente desde el 2026-11-29. La demora programada y el gancho verificador son **SOLO DISEÑO** hasta la fase 3 de construcción: hoy la verificación la invoca el productor antes de encolar y su tipo de control se declara «disciplina con herramienta», no gancho — la promoción corre por `regresion_y_promocion_de_controles`.

## Precedentes

- **Falla 4 (2026-10-24)**: publicación con el nombre de Sergio sin revisión editorial personal, desde un borrador de subagente.
- **Falla 12 (2026-11-28)**: foto con un menor publicada (pieza 265); el NO APTO llegó en auditoría posterior y se borró.
- **Falla 13 (2026-11-28)**: titular ilegible en frío publicado (pieza 266); lo borró el propio Sergio.

## Límites

- No juzga contenido ni concede autorizaciones: ejecuta la verificación mecánica y hace cumplir el veredicto existente.
- No es el cortacircuitos de LinkedIn: `linkedin_verification_circuit_breaker` sigue sin frenar la cola de Buffer por descanso de la cuenta; la demora de esta skill es de verificación y aplica igual con la cuenta sana.
- No reemplaza la certificación del kit en producción (frente dueño de la serie): verifica el kit ya certificado, en la salida.
- Si Buffer o el gancho no permiten la demora en un canal, el caso se declara y la pieza no se da por cubierta por esta skill.
