# Debate: Cuello de botella: las escrituras al repositorio exigen el botón de Sergio
tema: Cuello de botella: las escrituras al repositorio exigen el botón de Sergio
estado: abierto
turnos_max: 12
turno_actual: 0
participantes: Gemini,ChatGPT,Perplexity,DeepSeek,Qwen
convergencia: no

## Intervenciones

## Expediente (esquematizado por orden de Sergio, 2026-11-30)
- PROBLEMA (Sergio, 2026-11-30 21:05 PT): cada escritura interactiva al repositorio exige su tarjeta de «permitir»; él no siempre está listo para apretarla; si no la ve, la consulta se para. Él no quiere ser el cuello de botella del board.
- HECHOS VERIFICADOS: H1 arquitectura vigente A+B (consulta de autonomía, cerrada hoy): cola local ~/workspace/board-arquitectura/cola-repo/ + barrido autónomo diario 23:25 PT (cron sync-repo-board-nocturno, habilitado, primera corrida esta noche) + escrituras urgentes en UN lote por operación. H2 esta noche el trabajo del repo tomó 3 tarjetas en total (tres lotes), no una por archivo. H3 en los permisos activos NO hay grant durable para subidas a GitHub: toda subida interactiva seguirá pidiendo tarjeta. H4 la cola hoy guarda un solo archivo (el acta de autonomía).
- LÍMITES DUROS: Jarvis no puede aprobar en nombre de Sergio ni desactivar las salvaguardas del runtime | el saneado previo a publicar es innegociable | ante 429 o bloqueo, no forzar.
- PREGUNTA: ¿qué mecanismo adicional elimina el cuello de botella sin violar los límites? Evaluar: (a) cadencia del barrido — ¿diaria basta o debe subir, y a cuánto? (b) despachar la consulta a las votantes con el expediente aún en cola, sin esperar la subida (la URL llega al publicarse) — ¿válido o rompe la regla del repositorio? (c) canal de urgencias — ¿qué cuenta como urgencia que sí justifique una tarjeta? (d) cualquier otra vía que propongan.
- SE VOTA: mecanismo principal + cadencia + qué nunca debe esperar tarjeta + qué queda, si algo, para gesto de Sergio.
- FORMATO: I1|R1|<IA>|VOTO|ref:BOTELLA|v:<ADOPT|COND|REJECT>|conf:<0-100> y debajo máx. 5 puntos separados por « | », máx. 15 palabras cada uno: mecanismo principal | cadencia propuesta del barrido | qué nunca espera tarjeta | riesgo mayor | gesto residual de Sergio (o «ninguno»).
FRASE-VERIFICACION: Persistence reveals the path — el expediente es la fuente, la cita es la prueba.
- Cita la FRASE-VERIFICACION y el número de línea que ocupa en este archivo crudo.

## Intervenciones R1 (recibidas 2026-11-30 21:10 PT)
- DeepSeek (leyó por URL; citó la frase en línea 23 — el crudo la trae en la 18: salvedad −5 registrada): I1|R1|DeepSeek|VOTO|ref:BOTELLA|v:COND|conf:70 — mecanismo (b): despachar la consulta con el expediente en cola; la URL llega al publicarse | cadencia diaria 23:25, subir a 2-3/día si la cola crece | nunca espera tarjeta: la consulta ya emitida | riesgo: votar sobre expediente aún no público | gesto residual: aprobar el lote urgente si el barrido no llega.
- Perplexity (texto pegado, su excepción): I1|R1|Perplexity|VOTO|ref:BOTELLA|v:COND|conf:60 — cola local con despacho inmediato; subida en lote diferido | barrido cada 4 h + extra tras cada lote | saneado y respuestas nunca esperan tarjeta | riesgo: cola perdida o desfasada si el barrido falla | gesto: una tarjeta por lote urgente real.
- ChatGPT (leyó por URL; frase en línea 18, EXACTA): I1|R1|ChatGPT|VOTO|ref:BOTELLA|v:COND|conf:88 — cola local + lotes consolidados, una aprobación por operación | barrido cada 60 min 08:00-22:00 PT + nocturno | preparación, saneado y validación nunca esperan tarjeta; la publicación sí | riesgo: no existe grant durable GitHub | gesto: una aprobación por lote publicado. NOTA de ChatGPT: no adelantar expedientes como canónicos antes de publicarse; la fuente compartida sigue siendo el repositorio.
- Gemini (leyó por URL; frase en línea 18, EXACTA): I1|R1|Gemini|VOTO|ref:BOTELLA|v:COND|conf:85 — cron autónomo frecuente sobre la cola con saneado, sin operar si está vacía | cada 15-30 min solo con archivos en cola + cierre nocturno | prohibido despachar consultas sin URL publicada | riesgo: fallo no detectado del cron o 429 por barridos excesivos | gesto residual: solo hotfix de seguridad, corrupción crítica o publicación inmediata pedida por Sergio. Inciso (b): RECHAZADO — rompe la regla del repositorio.
- Qwen (leyó por URL; frase en línea 18, EXACTA): I1|R1|Qwen|VOTO|ref:BOTELLA|v:COND|conf:90 — despachar la consulta con identificador local | barrido cada 4 h o al acumular 3 archivos | la votación del expediente en cola nunca espera | riesgo: desincronización temporal con la versión publicada | gesto residual: ninguno, salvo la validación del lote diario.

## ACTA DE CIERRE — Consulta cuello de botella (2026-11-30 21:17 PT)
- Votos R1: DeepSeek COND 70 · Perplexity COND 60 · ChatGPT COND 88 · Gemini COND 85 · Qwen COND 90. Quórum 5/5, convergencia en el mecanismo, división en un inciso.
- VEREDICTO: ADOPTAR CON CONDICIONES:
  1. MECANISMO: la cola local + barrido autónomo es la vía; la cadencia diaria queda SUPERADA: barrido CADA 1 HORA (propuesta de ChatGPT; Gemini pedía 15-30 min — se adopta 1 h por el costo de tokens de las corridas vacías; Perplexity y Qwen pedían 4 h; DeepSeek, 2-3/día si la cola crece). Revisable si la cola lo exige.
  2. INCISO (b) NO ADOPTADO: despachar consultas sobre expedientes sin publicar rompe la regla del repositorio de Sergio (la fuente citable es la URL cruda fijada al commit; un borrador en cola puede cambiar tras el voto). Lo sostuvieron ChatGPT y Gemini contra DeepSeek, Perplexity y Qwen. Con barrido horario, la espera práctica de publicación es ≤1 h y el despacho sigue siendo sobre la URL publicada.
  3. SIN TARJETA, SIEMPRE: preparación de expedientes, saneado, validación, organización de lotes y las respuestas de ronda.
  4. CANAL DE URGENCIAS (único gesto residual de Sergio): hotfix de seguridad o fuga, corrupción crítica del repositorio, o publicación inmediata que él pida en sesión activa — siempre en UN lote, una tarjeta.
  5. Sin grant durable para GitHub (verificado), la publicación interactiva seguirá pidiendo tarjeta: por eso todo lo ordinario vive en la cola.
- APLICACIÓN: el cron sync-repo-board-nocturno pasa a barrido cada 1 hora el mismo día del acta; este expediente y el de Copilot suben por la cola, sin tarjeta.
