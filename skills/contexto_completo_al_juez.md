# Contexto completo al juez — ningún arbitraje sin el paquete entero

Ninguna pieza se pasa a un juez o árbitro sin el paquete completo: el texto íntegro de todas las skills que la rigen (leído de disco en esa misma corrida), la pieza exacta que se va a publicar o entregar, los hechos verificados del caso y el contexto que el juez necesita para evaluar — perfiles de referencia, órdenes vigentes de Sergio y qué cambió desde la ronda anterior. Úsala al armar CUALQUIER paquete de auditoría o arbitraje — p. ej. «pásalo por auditoría» o «que lo juzgue el board». NO usar para verificaciones mecánicas por script, que no juzgan.

Creada por orden de Sergio (2026-11-29, chat de LinkedIn): «Nueva skill. No puedes pasar nada a un juez si el juez no tiene todos los detalles y el contexto de lo que le estás enviando para que pueda evaluar lo que le envías.» Nace de la falla 19: el juez de la muestra v3 recibió 8 criterios improvisados por el productor, sin la skill de foto, y racionalizó una cara cortada como «encuadre editorial».

## La regla

**Sin paquete completo, la auditoría NO corre.** Un dictamen emitido sobre un paquete incompleto es inválido: no certifica nada y la pieza no sale con él. El productor no resume las skills ni elige «lo importante»: el juez recibe los documentos enteros, porque su trabajo es medir contra la norma, no contra la interpretación del productor.

**COMPUERTA DE PAQUETES (2026-12-04, estándar firmado del board de prompts):** todo encargo a otra IA desde esta skill pasa antes por ~/workspace/contexto-completo-prompts/validar_paquete.py; sin paquete válido, no hay despacho. El estándar íntegro vive SOLO en su sede única, la skill contexto_completo_prompts: esta línea es puntero y regla breve, no el texto. **DUPLICACIÓN_AUTORIZADA_MOTIVADA (L-10, 2026-12-04): autorizada solo para esta cita corta; el bloque completo vive únicamente en su sede, la skill `contexto_completo_prompts`.**

## El paquete — 5 componentes obligatorios

1. **Las skills rectoras, íntegras y de disco:** el texto completo de cada skill que rige la pieza y cada una de sus partes (para documentos: foto, titular, texto, presentación, estética y las demás de documentos que apliquen), leído de disco en la misma corrida en que se arma el paquete. Nada de listas de criterios redactadas por el productor.
2. **La pieza exacta:** el archivo o texto idéntico al que se publicaría o entregaría (render final, no borrador ni descripción). Si es visual, la imagen misma; si es texto, el texto completo en su idioma.
3. **Los hechos verificados del caso:** la materia contra la que se mide fidelidad y exactitud — fuentes, cifras y estado de verificación —, declarando lo que es Plan B o condición especial (p. ej. foto stock declarada, dictamen esperado ACOMPAÑA).
4. **El contexto y las órdenes vigentes que aplican:** perfiles de referencia (p. ej. el perfil visual con los ejemplos de Sergio), decisiones y correcciones de Sergio sobre esa pieza o formato, y la vara declarada cuando exista una comparación («que salga como estos ejemplos»).
5. **El historial de la pieza:** qué versión es, qué falló en las rondas anteriores y qué se corrigió — para que el juez verifique la corrección y no vuelva a juzgar lo que no cambió.

## El board puede preguntar — consulta ida y vuelta bajo el RÉGIMEN ÚNICO de rondas (máx. 3; B1, 2026-12-04)

Toda consulta al board y al mini board es de **ida y vuelta**, nunca un envío ciego, y corre bajo el **régimen único de rondas** (sede: `board_interno`): **máximo 3 rondas** de deliberación de preguntas por instancia; al cerrar la tercera sin definición, lo pendiente se asienta como «no consta» o disenso expreso y escala. (El «sin tope» ordenado por Sergio el 2026-12-03 quedó derogado por B1; ver el punto 8.)

1. **El paquete lo declara expresamente en su portada, desde el principio:** el board / mini board PUEDE HACER PREGUNTAS sobre lo que se le presenta, el director (Jarvis) las responde, y rige el **máximo de 3 rondas** para hacer sus consultas: la deliberación sigue mientras un juez tenga preguntas pendientes y quede ronda disponible. Cada juez concentra sus preguntas en bloques consolidados: nada de goteo pregunta a pregunta.
2. **Ronda = un bloque consolidado de preguntas del juez + un bloque consolidado de respuestas del director.** Las rondas se repiten hasta el máximo de 3: la deliberación se cierra cuando ningún juez tiene preguntas pendientes o al agotar la tercera ronda; entonces cada juez emite o confirma su dictamen, lo que no conste se asienta como «no consta» y lo no resuelto escala como disenso expreso. **La deliberación es POR INSTANCIA: el board tiene la suya y el mini board, al pasar el tema a él, abre la suya propia. La reemisión del Filtro 1 (doble destilado) NO es una ronda de preguntas: es un paso posterior y obligatorio con su propio régimen.**
3. **El director responde desde las fuentes verificadas** (el registro, el código, la evidencia de la corrida), nunca de memoria ni con invenciones; lo que no consta se responde como «no consta», con su límite.
4. **Formato esquemático y comprimido, obligatorio en ambos lados (optimización de tokens):** preguntas y respuestas en esquema — una línea por punto, directo al grano, sin prosa, sin repetir el contexto ya entregado en el paquete, sin preámbulos ni cierres. Si una respuesta cabe en una cifra, una fecha o un sí/no con su evidencia, va así. **Excepción de precisión (mini board, 2026-12-02): un punto puede expandirse lo mínimo indispensable cuando comprimirlo perdería precisión material (evidencia o cadena causal); la excepción cubre ese punto solo, no abre prosa general.**
5. **Preguntas y respuestas quedan en el acta** de la ronda, como parte del dictamen: una pregunta sin respuesta registrada es un pendiente de la consulta, no un detalle menor.
6. **Un veredicto emitido con una pregunta material sin responder es PROVISIONAL:** la ronda no se cierra hasta responderla o hasta que el propio juez la retire en la reemisión del filtro de estado final.
7. **El mismo régimen rige en el mini board** cuando el tema pasa a él tras el board: también ahí Jarvis pide las preguntas, responde él, bajo el régimen único (máx. 3 rondas) y con el mismo formato esquemático — la interacción es hasta llegar a una definición dentro del tope.
8. **RÉGIMEN ÚNICO (B1, 2026-12-04) — SIN EXCEPCIONES POR TEMA:** el «sin tope» asentado el 2026-12-03 (que a su vez había derogado el tope general de 2 rondas del 2026-12-02) queda DEROGADO por el régimen único de rondas: **máximo 3 rondas** de deliberación entre pares en todo el sistema de boards, con disenso expreso y escalada al cerrar la tercera sin acuerdo (sede: `board_interno`). El tope de 2 no revive: el tope vigente es 3, para ningún tema hay excepción. El bucle constructor/árbitro del gauntlet no es deliberación entre pares: corre hasta superar el listón y no consume estas rondas.

Precedente: el expediente de Pyme IO al board completo (2026-12-02) llevó la declaración en su portada; los jueces formularon 8 preguntas (Cohere 5, Gemini 3) y las respuestas del director quedaron asentadas en el acta junto a los dictámenes.

## Filtro adicional — consulta y respuesta de estado final, y el DOBLE DESTILADO (orden de Sergio, 2026-12-02)

Todo dictamen de board pasa por un filtro adicional de consulta y respuesta ANTES de que sus hallazgos muevan trabajo, y el conjunto pasa después por el mini board: es el **doble destilado**.

1. **Filtro 1 — consulta y respuesta con cada juez:** emitido el dictamen, el director le devuelve a CADA juez el **estado final verificado** del caso (qué hallazgos corresponden a estados intermedios o a auditorías previas ya corregidas, con la fase o la corrida que los cerró) y le pide reemitir: qué hallazgos **mantiene**, cuáles **retira** y su veredicto general sobre el estado final. Solo cuentan los hallazgos que SOBREVIVEN a esta respuesta; los retirados quedan registrados en el acta como retirados, con su causa — nunca se ejecutan correcciones contra hallazgos retirados ni se reportan como abiertos. Este filtro es obligatorio cuando el juez leyó por fragmentos (falla por tamaño ajustada, rige `distribucion_optima_al_board` paso 5) y recomendado siempre que el expediente narre historia con estados superados.
2. **Filtro 2 — el mini board destila:** los hallazgos sobrevivientes de todos los jueces pasan al mini board, que los consolida (un solo hallazgo por problema, con la severidad mayor sustentada), los prioriza y descarta lo duplicado o sin evidencia. Lo que sale del mini board es la lista ÚNICA que ordena correcciones, alimenta la batería de pruebas y se reporta a Sergio.

Precedente fundacional (2026-12-02, expediente de Pyme IO): tres jueces que leyeron fraccionado (Groq, Cloudflare, Z.ai) condenaron en su primer dictamen estados ya cerrados (pg_hba en trust, paquete v2 en la VM, cifrado age sin activar, proceso de carga sin versionado); tras la consulta de estado final, los tres retiraron esos hallazgos y los cinco asientos convergieron en los mismos cuatro abiertos reales.

## Límites

- El paquete se arma UNA vez por ronda y se reutiliza íntegro si el juez cambia (relevo de jueces): ningún juez de relevo recibe menos que el anterior.
- Datos sensibles fuera: al panel externo no se le pasan credenciales ni datos reales de clientes (regla vigente del board); el contexto es el del caso, no el de las cuentas.
- Si falta un componente y no se puede completar, se reporta el bloqueo — no se audita «con lo que hay».
