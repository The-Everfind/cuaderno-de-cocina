# Respuesta del board — Perplexity — 2026-12-01
Vía: EXCEPCIÓN registrada — texto completo pegado (enviado vía la URL de búsqueda propia de Perplexity porque su compositor rechazó la entrada tecleada; el texto enviado fue idéntico).

1. Cita literal de la FRASE-VERIFICACION: COLA-PATA-WEB-2026-12-01-VERIFICA-7391
2. Veredicto: NO SOLUCIONA (tal como está escrita)
3. Razones
- Cubre la causa principal, pero no la causa raíz. La falla ocurrió porque nadie comparó la lista de piezas en LinkedIn con los artículos web: cinco piezas quedaron 'pendientes' sin que el sistema lo notara. La sección describe un guardián que acompaña paso a paso, pero no exige una comparación sistemática entre lo publicado en LinkedIn/Buffer y lo publicado en la web. Si el guardián no registra una pieza, el error se repite. [una frase corta de esta viñeta quedó parcialmente oscurecida en la captura; termina '…que salga por fuera del flujo no tendrá registro ABIERTO.']
- No hay reconciliación del día. Falta un control contra una lista maestra, por ejemplo piezas planificadas contra artículos verificados. Ese control habría detectado las cinco piezas faltantes.
- 'Escala en minutos' no tiene umbral, destinatario ni acción. No indica cuántos minutos, a quién escala ni qué ocurre si nadie responde. Sin esos datos, un pendiente puede seguir envejeciendo.
- El guardián es un punto único de falla. No dice qué pasa si el guardián falla, no corre o se queda sin contexto. La falla original ya fue de un guardián ausente. Sergio la detectó, y la sección no cubre una detección independiente del guardián.
- La verificación no está definida con precisión. 'Accesible y figura en home o sitemap con fecha del día, en cada idioma' es correcto. Falta indicar quién la ejecuta (idealmente un chequeo automático independiente de la corrida), el código HTTP esperado y el manejo de caché o retraso del sitemap.
- No cubre el cierre de la corrida si falla la publicación web. No indica reintentos, si se bloquea la siguiente pieza o si se publica la web antes que LinkedIn. Tampoco cubre fallas de publicación parciales por idioma.
- La edición de suscriptores solo recibe procesos terminados, y eso es bueno. Pero falta decir qué hace si el día queda con piezas ABIERTAS: si se retrasa, sale corta con aviso o se bloquea.
- La regla de 'misma corrida' es una instrucción, no un mecanismo. Es la misma regla implícita que ya se incumplió. Sin un control técnico (por ejemplo, la corrida no puede marcarse como terminada si hay piezas sin web), la sección depende de que se cumpla por disciplina.
4. Lo que le falta
- Lista maestra del día, creada al inicio, con una fila por pieza e idioma. Una pieza existe en el registro desde el momento en que se planifica, no desde que entra a Buffer.
- Conciliación obligatoria antes del cierre y a horas fijas (por ejemplo, un corte intermedio y uno final). Comparar la lista maestra con lo servido.
- Verificador automático e independiente del guardián y de la corrida, que consulte URL y sitemap y escriba el resultado en el registro.
- Umbrales numéricos: por ejemplo, alerta a los N minutos de entrar a la cola sin web, y escalación a [truncado en el borde de la página en la captura].
- Responsable nombrado y canal de escalación, con un suplente. Incluye un latido (heartbeat) del guardián.
- Cierre técnico bloqueante: la corrida no pasa a 'terminada' con piezas ABIERTAS.
- Regla para la edición de suscriptores con procesos abiertos, y para fallas de publicación (reintentos, bloqueo, orden de publicación).
- Criterio de aceptación o prueba: reproducir el caso del 2026-11-30 (seis piezas, una con web) y confirmar que el sistema lo detecta en minutos.
5. Confianza: 85
