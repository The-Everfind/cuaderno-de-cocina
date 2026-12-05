# Board de cinco principales — cada principal con reemplazo de nivel 1, reemplazo de nivel 2 y cobertura cruzada

**Frontera de propiedad (L-07, Board Interno 2026-12-04 — un dueño por sub-función de «encargar a las IAs», tabla de jerarquías):** esta skill es dueña ÚNICA de la **composición del board y de los reemplazos por niveles (N1/N2 y cobertura cruzada)**; la deliberación hasta resultado único es de `research_de_board` y la matriz viva, de `gestor_ias_conectores`.


La estructura vigente del board: CINCO inteligencias artificiales principales, cada una con su reemplazo de nivel 1 y su reemplazo de nivel 2, y cobertura cruzada entre cadenas cuando una cadena se agota — p. ej. «¿cómo queda armado el board?» o «¿quién cubre si falla esta IA?». NO usar para la ficha individual de cada IA (rige `gestor_ias_conectores`, que guarda la matriz viva) ni para distribuir data (rige `distribucion_optima_al_board`).

## La regla (orden de Sergio, 2026-12-01, llamada)

«El board va a estar formado por cinco inteligencias artificiales principales. Cada inteligencia artificial principal va a tener un reemplazo de nivel uno y un reemplazo de nivel dos.» Y la cobertura: «si el segundo reemplazo falla, el reemplazo de otra inteligencia artificial puede acudir para reemplazarlo.»

## Criterios de nivel (orden de Sergio, 2026-12-01, llamada)

El nivel de cada IA lo fijan estos criterios, medidos con la evidencia verificada de la casa:

- **Nivel 1:** «las más eficientes, las más inteligentes, las que tienen un tope más alto de uso gratuito — esas son de nivel uno». De aquí salen las principales.
- **Nivel 2:** «las que fallan menos, tienen una cuota un poquito más acotada y que puedan servir para reemplazar a la de nivel uno».
- **Nivel 3:** «las que ya fallan un poco más, tienen cuotas más pequeñas y son menos inteligentes» — y en su primera formulación: «las que más fallan, esas van como tercer nivel». Es el fondo del sistema: quedan como último recurso, detrás de todas las cadenas; la cobertura cruzada se sirve de este nivel solo cuando una cadena se agotó.

El gradiente es uno solo y baja parejo: al descender de nivel bajan la inteligencia y la cuota gratuita, y suben las fallas.

## Escala de puntajes (orden de Sergio, 2026-12-01, llamada: «tienes que tener un sistema de evaluación de puntajes de cuál es mejor, cuál es peor»)

Cada IA tiene UN puntaje, calculado desde la evidencia verificada de la matriz del gestor — nunca desde un ranking externo solo — con cinco factores de 0 a 10:

| Factor | Peso | Qué mide |
|---|---|---|
| Inteligencia | 30 % | Calidad verificada: ranking de Arena y veredictos de la casa |
| Cuota gratuita utilizable | 25 % | El tope real de uso gratuito (llamadas/tokens por día o mes) |
| Confiabilidad | 25 % | El inverso de sus fallas: congestión, bloqueos, silencios, rebotes |
| Conexión | 10 % | API directa que responde > lee el repo > solo texto pegado |
| Tope por mensaje | 10 % | El bloque máximo que acepta en un envío |

**Mecánica del puntaje (Sergio, 2026-12-01):** «asignar un puntaje por cada cosa buena y por cada cosa mala que tenga cada IA, y al final van a tener un puntaje y van a ser evaluadas y escaladas — ahí vas a determinar cuáles son de nivel uno, nivel dos, nivel tres». Cada factor se puntúa como un libro mayor de su evidencia en la matriz: cada rasgo bueno verificado SUMA y cada rasgo malo verificado RESTA (una distribución cerrada sin incidentes suma; un episodio de congestión, un bloqueo o un silencio resta), y el saldo de cada factor se normaliza a 0–10 antes de aplicar los pesos. El puntaje final ordena la escala completa del board, y el nivel de cada IA sale de su puntaje final por las bandas — no se asigna a ojo ni por antigüedad.

Bandas: **Nivel 1 ≥ 8,0 · Nivel 2 de 6,0 a 7,9 · Nivel 3 < 6,0.** El puntaje se recalcula cuando la evidencia cambia (una falla nueva, una cuota nueva, una verificación de seis puntos) y cada recálculo se registra con fecha en la matriz.

**Reevaluación quincenal (orden de Sergio, 2026-12-01):** «ese puntaje se reevalúa de acuerdo al desempeño, de manera quincenal». Cada dos semanas TODOS los puntajes se recalculan desde el desempeño del período — el libro mayor de cosas buenas y malas de esa quincena en la matriz — y los niveles y las cadenas se re-derivan del nuevo orden en el mismo acto, con registro fechado de cada cambio. La reevaluación quincenal convive con los recálculos por evento (falla nueva, cuota nueva, ingreso de una IA): el evento mueve el puntaje cuando ocurre; la quincena lo re-mide todo contra el desempeño real.

**Ingreso de una IA nueva (orden de Sergio, 2026-12-01):** «cuando ingrese una nueva inteligencia artificial inmediatamente tienes que escalarla, o sea, darle un puntaje y reacomodarla». En el mismo acto de su alta: pasa la verificación de seis puntos, se le calcula el puntaje con la evidencia de esa verificación y se reacomoda el board — la nueva entra en la banda y en la cadena que su puntaje manda, y las demás se mueven lo que el nuevo orden exija. Ninguna IA nueva queda «en observación» sin puntaje ni lugar. **Autoridad provisional (decisión de Sergio, 2026-12-01):** la nueva entra con puntaje, nivel y lugar desde el primer día, pero NO entra en cadenas de arbitraje hasta completar las piezas de prueba que fije el frente — en producción y en cobertura sí opera según su puntaje. La cobertura cruzada elige siempre a la disponible con el puntaje más alto que tenga la especialidad necesaria: «cualquiera de las otras inteligencias más óptimas puede reemplazarlo» (Sergio, 2026-12-01) — sin importar de qué cadena venga, respetando que ninguna familia se juzgue a sí misma.

La evaluación de niveles del board aplica estos criterios con los detalles de fallas, limitaciones, conexiones y créditos de cada IA (matriz del gestor) y re-deriva el armado cuando la evidencia cambia; ningún armado se sostiene contra una medición nueva.

## La estructura

- **Cinco principales**, elegidas por función y por evidencia verificada de la casa (calidad × disponibilidad × cuota utilizable), no por ranking externo solo.
- **Cada principal tiene su cadena**: reemplazo de nivel 1 (entra al primer fallo, al 100 %, en la misma corrida) y reemplazo de nivel 2 (entra si el nivel 1 también falla).
- **Cobertura cruzada**: si la cadena completa falla (principal + nivel 1 + nivel 2), acude un reemplazo de OTRA cadena con la especialidad necesaria. Las cadenas son órdenes de prioridad sobre un pool compartido: una misma IA puede ser reemplazo en más de una cadena.
- **Jarvis tiene dos presencias distintas** (orden de Sergio, 2026-12-01: «lo faltas tú ahí — tu agente… un agente tuyo también va a estar dentro del board»): el **director** fuera de las cinco (gestor y evaluador, como en el mini board) y un **agente Muse dentro del board** (nombre fijado por Sergio, 2026-12-01: «cambia eso que dice tu agente por Muse»), miembro pleno a efectos de puntaje y escala: aparece en la tabla con su puntaje y su nivel, y ocupa en las cadenas el lugar que su puntaje manda, como cualquier otra IA. El agente Muse no juzga la producción del propio Jarvis director: la independencia de familias para juzgar sigue intacta.
- Solo cuando la cadena y la cobertura cruzada se agotan se escala a Sergio, con las soluciones ya evaluadas (principio general del 2026-11-30).

## Armado vigente — v4 (recalibrado el 2026-12-01 tras la BAJA de Qwen; reemplaza al v3 en este mismo sitio)

El v3 (aprobado por Sergio el 2026-12-01: «Apruebo: aplica el armado v3») quedó recalibrado el mismo día por la baja de Qwen — orden expresa de Sergio («Sácala y reorganiza todo el sistema… recalibra todo»): su sesión depende de un gesto suyo en persona cada vez que cae (el rompecabezas del ingreso), así que en la práctica no sirve. Los huecos se rellenaron por la precedencia vigente — pool por puntaje con especialidad acreditada — respetando la independencia y el uso restringido de Groq. **Doble lógica declarada:** la función nombra a las principales; el puntaje ordena los reemplazos y la cobertura.

| Principal (función) | Nivel 1 | Nivel 2 |
|---|---|---|
| **Gemini** — producción general; la cuota gratuita más holgada; lee el repo | DeepSeek | Muse |
| **ChatGPT** — auditoría adversarial; lee el repo | Gemini | DeepSeek |
| **Claude** — árbitro final de diseño y piezas de riesgo | Gemini | ChatGPT |
| **DeepSeek** — razonamiento y código; el gratuito más confiable de la casa; lee el repo | Muse | MiniMax |
| **Cohere** — frente por API | Groq (relevo API $0, uso restringido) | Muse |

Recalibración tras la baja: en la cadena 1, el nivel 2 lo toma **Muse** (8,52 — el mayor puntaje disponible del pool con la especialidad); en la cadena 4, Muse sube de nivel 2 a nivel 1 (8,52) y **MiniMax** (8,13) entra de nivel 2. Muse carga tres puestos (N2 de la 1, N1 de la 4, N2 de la 5): si se degrada, las tres cadenas caen al pool por puntaje en la misma corrida (cascada declarada). Los demás puntajes no cambian: la baja no mueve ninguna banda. Notas que siguen del v3: **Muse sale de la cadena de auditoría** por independencia — sustituye en ejecución, jamás certifica su propio trabajo; queda solo para arbitrajes puntuales sobre piezas ajenas. **Groq** es el relevo API de la cadena 5, con uso restringido (votos y consultas cortas que suman, bajo el principio de protección de cuota); su verificación de seis puntos se ejecutó el 2026-12-01 y su puntaje de ingreso es 8,13 (Nivel 1). **MiniMax encabeza el pool** para el volumen.

Pool de cobertura cruzada (reserva prioritaria, no límite absoluto — cubre la disponible de mayor puntaje con especialidad acreditada, esté o no en el pool): MiniMax, Perplexity (solo texto pegado, sin persistencia), Mistral y Claude según especialidad; NotebookLM solo como biblioteca de fuentes (no ejecuta tareas conversacionales); Grok entra al pool cuando su límite se levante. **Histéresis quincenal ≥0,30:** en la reevaluación, una cadena solo se reordena si el puntaje nuevo supera al vigente por 0,30 o más — nada de rotar cadenas por ruido. Tope por mensaje de Claude: OBTENIDO el 2026-12-02 por pregunta directa en su chat (método vigente: pregunta directa a la propia IA, nunca tanteo ni sonda de envíos — rige el punto 5 de la verificación de seis de `gestor_ias_conectores`): no existe cifra fija documentada; su límite es la ventana de contexto acumulada + el límite de uso por horas, con 131.341 B en adjuntos como mínimo empírico comprobado (detalle y cita en la tabla de `propagacion_actualizaciones_skills`). Asientos eliminados por orden de Sergio (2026-12-01) y fuera de toda cadena: Copilot, GLM y Qwen. El asiento de Kimi está vacante: su reemplazo entra solo tras pasar la verificación de seis puntos de `gestor_ias_conectores` y ocupa el lugar que la evaluación de niveles le asigne.

## El flujo

1. Toda tarea del board se asigna a la principal de su función.
2. Al primer fallo verificado de la principal, su nivel 1 la reemplaza al 100 % en la misma corrida, con el contexto completo — nunca se espera a la caída (rige la escalera de `provider_quota_contingency_ladder`).
3. Si el nivel 1 falla, entra el nivel 2 igual.
4. Si la cadena se agota, cobertura cruzada con precedencia declarada: nivel 1 de otra cadena → nivel 2 → pool por puntaje con especialidad acreditada → Sergio. El director asigna respetando siempre que ninguna familia se juzgue a sí misma.
5. Cada descenso se registra en la matriz del gestor con fecha y causa; la composición de esta skill se actualiza en el mismo acto cuando un asiento cambia (alta verificada, baja por orden de Sergio o reemplazo votado).

## El proceso completo cuando Sergio dice «va al board» (orden de Sergio, 2026-12-02, llamada; afinado el mismo día)

Cuando Sergio ordena que algo «va al board», corre TODO este proceso, sin saltarse pasos ni invertir el orden:

0. **COMPUERTA PREVIA — DEFINICIÓN CERRADA POR SERGIO (orden de Sergio, 2026-12-02 20:58 PT):** mientras Sergio está DEFINIENDO qué se envía al board — dictando alcance, criterios, ejemplos e insumos — NO se envía NADA: ni el paquete, ni precisiones sueltas, ni insumos parciales, ni al board ni a su coordinador. Enviar con la información incompleta gasta tokens y contamina la corrida. Todo lo dictado se acumula en el expediente local. Al cerrar el dictado, Jarvis pregunta literalmente: **«Sergio, ¿ya terminaste de definir? ¿Lo envío al board?»** — y solo con su sí se distribuye, en UN solo envío consolidado con todo lo definido. Es la misma norma de no ejecutar durante el dictado (AGENTS.md), aplicada al envío al board. Precedente: la revisión de interoperabilidad de Pyme IO del 2026-12-02, despachada en envíos sucesivos mientras Sergio seguía definiendo el listón — él lo cortó: «¿Por qué has mandado cosas al board si todavía no hemos terminado de definir qué cosas le vas a enviar? No tienes la información completa… Sí, porque te gastas tokens».

**LA VARA DE PYME IO — SE DECLARA A TODO EL BOARD EN CADA PAQUETE (orden de Sergio, 2026-12-03 00:39 PT):** «Nuestro programa Pyme IO tiene que ser el mejor programa modular del mundo.» Todo paquete al board o al mini board sobre Pyme IO abre declarando esta vara como el listón que gobierna la corrida: los asientos juzgan contra ella — no contra «suficiente», ni contra el promedio de la competencia — y la lista única la refleja en sus exigencias. Es la misma vara ya declarada por módulo (el mejor e-commerce del mundo, el mejor programa de marketing integral del mundo), elevada al programa completo. **DECLARACIÓN DE LO NECESARIO (orden de Sergio, 2026-12-03 00:40 PT):** la vara no se invoca en abstracto — en la primera corrida de cada tema, cada asiento DECLARA por escrito qué considera necesario para que Pyme IO sea el mejor programa modular del mundo en ese frente (criterios concretos y medibles, con su evidencia: competencia, foros, su búsqueda propia en GitHub); el cruce contrasta las declaraciones y el mini board destila la definición firmada de «el mejor del mundo» para ese frente, contra la cual se juzga todo lo demás.

1. **Board completo, con cruce de preguntas y respuestas, bajo el régimen único de rondas (máx. 3; sede: `board_interno`, B1).** Los jueces no votan aislados:
   - **Ronda 1 — posiciones:** cada asiento responde las preguntas del encargo y, en la misma respuesta, formula las preguntas que tenga sobre el material y sobre lo que espera de los demás asientos.
   - **Ronda 2 — el cruce:** cada asiento recibe TODAS las posiciones de la ronda 1 y las preguntas que los demás le dirigieron; las responde una por una y puede ajustar su veredicto **declarando la causa del ajuste**. El veredicto firme es el de la última ronda corrida (la 2, o la 3 si se abre), nunca el de la 1. Las respuestas de la ronda 2 se emiten en paralelo: ningún asiento espera el cruce de otro para responder.
   - **Ronda 3 — cierre (solo si sobreviven contradicciones tras la 2):** cruce final sobre los puntos en disputa. Si al cerrar la tercera no hay acuerdo, el desacuerdo queda como disenso expreso en el acta y escala al mini board — no hay cuarta ronda.
   - El intercambio completo — preguntas, respuestas y ajustes con su causa — queda registrado en el acta de la ronda. Un voto sin su cruce registrado no cuenta como voto de esta ronda.
   - Un asiento que no responde el cruce se reemplaza por su cadena en la misma corrida, y el reemplazo hereda las preguntas pendientes dirigidas al asiento y las responde dentro de la misma ronda 2 (rige «El flujo» de esta skill y la escalera de `provider_quota_contingency_ladder`).
2. **La respuesta del board pasa al mini board CON EL CONTEXTO COMPLETO — con compuerta de verificación.** Antes de distribuir al mini board, Jarvis (el director) comprueba que el paquete contiene, íntegros, los cuatro componentes: (a) el planteamiento o expediente original, (b) la evidencia (pruebas, mediciones, actas previas), (c) el acta del board completo con su cruce de preguntas y respuestas, y (d) el veredicto firme de la última ronda corrida. Si falta uno, la distribución NO sale: se completa primero. Sin ese contexto el mini board no puede juzgar — un traspaso sin contexto invalida la ronda (rige también `contexto_completo_al_juez`).
3. **Mini board, también con cruce de preguntas y respuestas, bajo el mismo régimen único (máx. 3 rondas)** (posiciones → cruce con ajustes declarados → cierre si hace falta). Con el contexto completo verificado en mano, el mini board destila todo en la **lista única priorizada** y revisa los últimos detalles; su cruce queda registrado en su acta. Al mini board le rigen las mismas reglas que al board completo: reemplazo por su cadena si un asiento no responde el cruce, voto sin cruce registrado no cuenta, y antes de construir se verifica que su acta trae el cruce completo, igual que en la compuerta del paso 2.
4. **Correcciones y construcción.** Se construye SOLO desde la lista única del mini board; ningún veredicto suelto del board completo se construye sin pasar por ese destilado.
5. **DINÁMICA DE PREGUNTAS Y RESPUESTAS CON EL DIRECTOR — en el board Y en el mini board (orden de Sergio, 2026-12-02 21:30 PT):** la corrida no es un paquete cerrado. En cada instancia (board completo y mini board):
   - Los asientos preguntan al director y piden la data adicional que necesiten para juzgar, en cualquier momento de la corrida; el director responde DENTRO de la misma corrida, con la evidencia del expediente — nunca de memoria ni improvisando.
   - Los asientos pueden también buscar por su cuenta (foros y fuentes del tema) y traer lo hallado al debate; las coincidencias y diferencias con el material del director quedan registradas.
   - **BÚSQUEDA PROPIA EN GITHUB — DEBER DE CADA ASIENTO (orden de Sergio, 2026-12-03 00:36 PT):** en toda corrida cuyo tema admita apoyos de software, cada asiento busca POR SU CUENTA en GitHub programas de código libre y gratuito que puedan aportar al tema (piezas, patrones o referencias) y los trae al debate con su evidencia: licencia leída, señales del repo (estrellas, actividad, issues) y reviews de usuarios cuando existan. El barrido del director (p. ej. la G10) es el piso, no el techo: el aporte propio de cada asiento se cruza con él y las coincidencias y diferencias quedan en el acta.
   - Toda pregunta y su respuesta quedan registradas en el acta de la instancia.
   - Si la data pedida no existe en el expediente, el director lo declara expresamente y el punto entra a la lista única como hueco — no se rellena con invenciones.
   - Esta dinámica convive con el cruce entre asientos (pasos 1 y 3) y con el régimen juez↔director de `contexto_completo_al_juez`: no los sustituye; es el canal abierto de la corrida. Precedente: la revisión de interoperabilidad de Pyme IO del 2026-12-02 — Sergio: «Interactúa con ellos: diles si tienen preguntas, si necesitan data adicional, y se la das» · «ellos también lo busquen».

**Régimen único de rondas (B1, 2026-12-04; sede: `board_interno`):** toda deliberación entre pares de este proceso — el cruce **entre asientos** y las preguntas **juez↔director** de `contexto_completo_al_juez` — corre con **máximo 3 rondas** por instancia (board y mini board, cada una con su propio conteo); al cerrar la tercera sin acuerdo, el desacuerdo se asienta como disenso expreso y escala en vez de seguir deliberando. Queda derogado el régimen anterior de este texto («2 firmes») y cualquier «sin tope». El bucle constructor/árbitro del gauntlet no es deliberación entre pares: corre hasta superar el listón y no consume estas rondas. Las contradicciones que sobrevivan a la última ronda no se resuelven en el board: pasan íntegras en el acta y las destila el mini board en su lista única.

Este proceso es el que imprime el plan de `distribuir.py` en cada corrida: el plan del script manda, y esta sección es su fuente.

## Árbitro vigilante en TODO envío al board (orden de Sergio, 2026-12-03 11:44 PT)

Sergio dictó: «Cuando se le manda algo al board tiene que tener el agente vigilante. Que todo esté funcionando, esté revisando, que no se detenga el proceso.» Y ordenó: «Aséntalo en el script y en el skill.»

- **Ninguna corrida del board se despacha sin su agente vigilante asignado ANTES del primer envío** — board completo, mini board y research de board incluidos. El vigilante es un árbitro distinto del ejecutor/coordinador de la corrida, con manifiesto de vigilancia de la tarea validado por `~/workspace/arbitro-de-proceso/arbitro.py` (skill rectora: `arbitro_de_proceso`, noveno protocolo primario). Sin manifiesto válido no hay despacho: el vigilante es parte del pre-vuelo.
- El vigilante revisa paso a paso, contra la evidencia real, que todo esté funcionando: rondas que avanzan, asientos que responden, rutas vivas y reemplazos aplicados. Ante una señal (sin avance al 50 % de la ventana, asiento sin respuesta, ruta caída, ejecutor detenido, estado divergente) ACTÚA en el acto por su escalera — indagar la causa → empujar → redespachar → reasignar → ruta alterna → problema al mini board con el paso EN CONSULTA y el resto avanzando — para que el proceso no se detenga.
- El script `distribuir.py` imprime esta regla en cada plan (constante `ARBITRO_VIGILANTE_BOARD`) y su validación en código impide emitir el plan si el bloque falta o está incompleto.
- **COMPUERTA DE PAQUETES (2026-12-04, estándar firmado del board de prompts):** todo encargo a otra IA desde esta skill pasa antes por ~/workspace/contexto-completo-prompts/validar_paquete.py; sin paquete válido, no hay despacho. El estándar íntegro vive SOLO en su sede única, la skill contexto_completo_prompts: esta línea es puntero y regla breve, no el texto. **DUPLICACIÓN_AUTORIZADA_MOTIVADA (L-10, 2026-12-04): autorizada solo para esta cita corta; el bloque completo vive únicamente en su sede, la skill `contexto_completo_prompts`.**

## Límites

- La ficha viva de cada IA (cuota, estado, errores) vive en `gestor_ias_conectores`; esta skill fija la estructura y el flujo, y cita la matriz sin reimprimirla.
- Ningún asiento entra a una cadena sin pasar la verificación de seis puntos (acceso gratuito · API · lectura de GitHub · límite de uso · tope por mensaje — obtenido por pregunta directa a la propia IA, nunca por tanteo · mejor comunicación con el repo).
- La estructura no anula los niveles por modo de acceso del gestor (FRENTE / penúltimo / último recurso): ordenan el uso dentro de cada cadena.
