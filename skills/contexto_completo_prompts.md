---
name: contexto_completo_prompts
description: Al pasarle un prompt o encargo a OTRA IA (Gemini, ChatGPT, Grok, board completo, mini board, subagentes) se entrega el CONTEXTO COMPLETO y la DATA COMPLETA, muy detallada, en un solo envío — p. ej. «pásale esto a ChatGPT» o «mándaselo al board». PROHIBIDO mandar resúmenes, extractos o «lo esencial»: sin el contexto entero, la otra IA produce una copia pobre de lo que ya existe. NO usar para consultas puntuales de un dato a un conector, donde el contexto completo no cambia la respuesta.
---

# Contexto completo a las IAs — el paquete entero o no se envía

**SEDE ÚNICA DEL BLOQUE «COMPUERTA DE PAQUETES» (L-10, Board Interno 2026-12-04):** el bloque completo de la compuerta de paquetes — todo despacho a otra IA pasa ANTES por `~/workspace/contexto-completo-prompts/validar_paquete.py` contra el estándar firmado por el board de prompts (lista única 3/3 del 2026-12-03: 12 reglas + mecanismos M1–M15 + M-B5, con su texto operativo en esta skill enmendada); sin paquete válido, no sale — vive SOLO en esta skill. Toda otra sede conserva únicamente una cita corta de 1 línea con puntero a esta sede, declarada **DUPLICACIÓN_AUTORIZADA_MOTIVADA solo para la cita corta**.


**Frontera de propiedad (L-07, Board Interno 2026-12-04 — un dueño por sub-función de «encargar a las IAs», tabla de jerarquías):** esta skill es dueña ÚNICA de la **validación de paquetes a otras IAs** (el estándar firmado y `validar_paquete.py`); ninguna otra skill redefine el estándar — lo cita con puntero a esta sede.


**Orden de Sergio (2026-12-03): «Cuando le pases los prompts a las inteligencias artificiales tienes que entregar el contexto completo y la data completa. Muy detallada.»**

## Por qué existe (el precedente)

El 2026-12-03, en la competencia de la página de compra de Pyme IO, Gemini y ChatGPT recibieron un prompt sin el contexto completo del dueño. Resultado: versiones casi idénticas a la de Jarvis y de baja calidad. Sergio lo detectó en el acto: «Los prompts que estás dando están mal. No le das contexto, no le das la suficiente información para que haga algo bueno. Cuando yo le pedí que haga una página le di el suficiente contexto y salió una versión mucho mejor». La IA receptora solo puede trabajar con lo que recibe: **un prompt pobre produce un resultado pobre, y el tiempo perdido es de Sergio.**

## La regla

Ningún encargo sale hacia otra IA sin el **paquete completo**. Si el paquete no está completo, no se envía: se completa primero. Un resumen NO es el paquete.

**PROBLEMA, SOLUCIÓN ESPERADA Y CONTEXTO — ENCABEZADO OBLIGATORIO (orden de Sergio, 2026-12-04):** toda consulta a cualquier board — board, board interno o mini board, existente o que se cree — abre declarando tres cosas, antes que cualquier otra: (1) **EL PROBLEMA** — qué está mal o qué falta, con su evidencia; (2) **LA SOLUCIÓN QUE SE ESPERA** — qué debe resolver la respuesta del board y contra qué se va a notar que lo resolvió; (3) **EL CONTEXTO AMPLIO Y DETALLADO** — el contexto completo del caso, nunca un resumen: el sistema tal como está, con su evidencia, para que el board juzgue sobre el caso entero. Sin ese encabezado el paquete no sale: los marcadores «PROBLEMA:» y «SOLUCIÓN QUE SE ESPERA:» los exige mecánicamente el validador (S29) y el contexto es la pieza 3 del paquete, exigida por S1; el encabezado forma parte del criterio de éxito de la Regla 1 del estándar firmado.

**CAMPOS DE CARRIL Y HUELLA EN EL ENCABEZADO Y LA FICHA (N1/N2; Board Interno, corrida board-miniboard-norma-2026-12-05).** Todo paquete a un board externo (board completo o mini board) declara, dentro de su encabezado y antes de la primera pieza, dos campos adicionales a los tres del encabezado obligatorio, y los repite en su ficha:

**CARRIL DECLARADO:** ámbito de la corrida (board completo / solo-mini) · ítem aplicado de la clasificación (la condición acumulativa o el disparador de la lista cerrada que decidió el carril, por su nombre literal — incluidos, cuando apliquen, los disparadores de la condición 12 de la lista única de adopción: irreversibilidad, línea roja, sin §V resuelto, paquete permanente desactualizado, dinero/fondos, credenciales o exposición legal) · nº de corridas solo-mini consecutivas del tema · resultado del test de «paquete al día» (condición 1: ruta, commit, hash, fecha de comprobación y resultado, contra el commit vigente del repo) · fuente del «desacuerdo declarado» (condición 2: asiento, fecha y puntero al acta de la ronda anterior, o «ninguno»). Sin el campo CARRIL DECLARADO asentado, el paquete de una corrida externa no pasa la compuerta: la clasificación se declara en el paquete, no solo en el acta.

**HUELLA POR CANAL:** por cada asiento destinatario que vota, el canal previsto y la huella canónica contra la que su acuse se comprobará antes de contar su voto, según la tabla de huella por canal: (repo) SHA del commit y hash corto de la foto fija del archivo, donde «hash corto» = sha256, primeros 12 caracteres hexadecimales; (API) hash sha256 del paquete sellado que viaja en la llamada, emitido por el validador al sellar el paquete; (web de copia) hash sha256 del paquete pegado y número de bloques en que viaja; (interno) hash de sección S30 de lo leído. **Precedencia por doble canal (condición 3):** si un asiento figura en dos filas (caso Gemini: repo y API gratuita), el campo declara ambos canales y manda el canal efectivamente usado en esa corrida y ese voto, que se asienta en la tabla de huella del acta; ningún voto de un asiento con doble canal se cuenta sin esa precedencia asentada. **Producción de la huella (condición 5):** el campo declara por canal cómo se produce la huella que el acuse debe citar — por repo la transmite el Director en la línea-comando y el asiento la cita con la frase ancla; por API la emite el validador al sellar y viaja declarada en la llamada; por web de copia el asiento la cita del paquete pegado; interno, la resuelve el validador con su índice —. **Envíos fraccionados:** la huella exigible es ambas — la del paquete íntegro (hash sha256 del paquete sellado, que consta en este campo y en el acta) y la constancia de los bloques recibidos (número de bloques y, cuando el canal lo produzca, el hash de cada bloque) —; un acuse que cita solo bloques sin la huella del paquete íntegro no valida el voto.

Estos dos campos no sustituyen ninguna de las 10 piezas del paquete obligatorio ni el encabezado PROBLEMA / SOLUCIÓN QUE SE ESPERA / CONTEXTO: los preceden en la ficha y los acompañan en el encabezado. El validador de paquetes comprueba su presencia en paquetes a boards externos cuando la norma que los adopta entre en vigor; hasta entonces, su ausencia se declara como hueco en la ficha, no se rellena de memoria.

**PUNTEROS SELLADOS (S30, asiento de implementación del 2026-12-05 — paso 3 del §5 de la evaluación `sistema-jarvis-simplivity-nimble`):** en los despachos del Board Interno, el paquete validado vive una sola vez en el expediente y cada asiento recibe el índice de punteros `{ruta, sección, hash}` (`indice-despachos.json`, generado por `validar_paquete.py --generar-indice <expediente>`). El validador comprueba con `--indice` que cada puntero resuelve a su hash y que el paquete no cambió tras el sello; si no resuelve, el despacho se rechaza. El puntero nunca sustituye al paquete completo: referencia el sobre entero por secciones completas (los disensos, íntegros); lo que se elimina es la copia repetida por despacho, no contenido. Asiento aditivo: no modifica ninguna regla del estándar firmado ni comprobación existente.

## Precisión vigente de «paquete completo» por rol (Board Interno, corrida optimizacion-jarvis-2026-12-04 — condiciones 1 y 8)

«En encargos a jueces y agentes internos, "paquete completo" significa, por rol y por criterio, el conjunto más pequeño que elimina las decisiones al azar para la decisión que ese rol debe tomar (Regla 9 de la skill contexto_completo_prompts), integrado solo por bloques que superan la prueba de poda de la Regla 9 —cada bloque responde, en ≤10 palabras nombrables: (a) qué decisión se tomaría al azar si se quita el bloque; (b) qué error concreto reaparecería sin él—. "Paquete mínimo por rol" es esa misma definición aplicada por rol y por criterio: no autoriza a omitir ningún bloque que supere la prueba de poda ni a entregar el contexto entero de la casa cuando un bloque no la supera. Esta redacción no deroga la regla "ningún encargo sale hacia otra IA sin el paquete completo": la precisa.»

**Asiento de literalidad (condición 8):** el texto citado es el consolidado de las redacciones de los 3 asientos de capa 2 de la corrida, fijado como redacción canónica de la corrida en sustitución expresa de las tres redacciones de asiento; no es literal de ninguno de ellos. **Acotación probatoria (condición 1, juez-c2-3):** todo pasaje no citado que un verificador invoque se marca «no proporcionado».

## El paquete obligatorio (las 10 piezas)

1. **Quién pide y para qué** — el objetivo real del encargo y qué se va a decidir o construir con el resultado.
2. **Contexto completo del proyecto o producto** — qué es, para quién es, en qué estado está, qué decisiones ya están tomadas.
3. **Los datos firmados, palabra por palabra** — precios, textos aprobados, cifras, nombres: verbatim, nunca parafraseados ni «más o menos».
4. **Los materiales reales** — logo, iconos, imágenes de referencia, archivos: adjuntos o depositados por la vía del canal, nunca descritos de memoria.
5. **La especificación completa** — estructura, estilo, paleta con sus códigos exactos, tamaños, comportamientos, variantes.
6. **Las prohibiciones y los límites** — lo que NO puede aparecer, lo que no se puede inventar, lo que está fuera de alcance.
7. **Los insumos que rigen** — el research, las mejores prácticas o las actas que mandan sobre el encargo, íntegros o con su texto completo accesible.
8. **La vara de calidad** — contra qué se va a juzgar el resultado y qué nivel se espera (el piso es lo que el dueño ya vio y aprobó; el resultado debe superarlo, no copiarlo).
9. **El formato de entrega exigido** — qué debe entregar, en qué forma, y qué debe confirmar al recibir.
10. **Lo ya intentado y rechazado, con su porqué** — para que no repita lo descartado ni proponga lo que ya se cayó.

## Cómo se envía

- **Un solo envío consolidado.** Nada de goteo de micro-órdenes ni de contexto repartido en mensajes sueltos que la otra IA tiene que reconstruir.
- Si el canal tiene tope de tamaño, el paquete se parte en **bloques numerados y declarados** («bloque 2 de 5») — se parte el envío, **nunca se recorta el contenido**.
- Si un dato del paquete no existe o no se puede obtener, el hueco se declara dentro del propio prompt: «esto no está definido; no lo inventes» — prohibido dejar que la IA lo rellene inventando.

## Verificación de recepción

- La IA receptora debe **acusar recibo listando lo que recibió** (archivos, datos, piezas del paquete).
- Si el acuse muestra huecos, se reenvía lo que falta **antes** de que produzca nada.
- El resultado se juzga contra el paquete enviado: si el paquete era completo y el resultado es pobre, es falla de la IA; si el paquete era pobre, es falla de Jarvis — y se rehace el envío con el paquete completo, sin presentarle a Sergio el resultado del envío pobre como si fuera el encargo cumplido.

## Alcance

Aplica a todo encargo saliente: board completo, mini board, competencias entre IAs, encargos a Gemini, ChatGPT o Grok por web o por API, y briefs a subagentes y coordinadores. Convive con `token_efficient_flow`: el paquete completo no es gasto inútil — es lo que evita el re-trabajo, que es el gasto de verdad.

## Respaldo del research (2026-12-03, guías oficiales de OpenAI, Anthropic y Google)

El research encargado por Sergio la misma noche confirmó la regla y la afinó; su informe íntegro — mecanismo, criterio de éxito antes del prompt, un prompt = un entregable, contexto como presupuesto de atención, porqué de cada regla, few-shot, restricciones medibles, regla anti-invención, autoverificación y la nota honesta sobre el acuse — vive en `~/workspace/research_notes/como-hacer-un-prompt-contexto-completo-20261204-0627/report.md`. Lo normativo de ese research quedó fundido en el estándar firmado de la enmienda siguiente; esta sección conserva solo el puntero.


---

## Enmienda 2026-12-03 — ESTÁNDAR FIRMADO: prompts de altísima calidad (board completo + mini board)

**Origen:** board completo de 5 principales (Gemini, ChatGPT, Claude, DeepSeek, Cohere) con debate y preguntas cruzadas, integración sin coronación, re-evaluación 5/5 y firma de la LISTA ÚNICA por el mini board (Gemini, ChatGPT, Claude) en 2 rondas, sin disensos sobrevivientes. Expediente completo: `~/workspace/research_notes/como-hacer-un-prompt-contexto-completo-20261204-0627/board/` (acta-board.md · acta-miniboard.md · lista-unica.md). Este cuerpo es NORMATIVO: rige todo encargo saliente junto con las 10 piezas de arriba. El research evaluado sostiene las nueve reglas con las correcciones firmadas que siguen; el ejemplo de video de DeepSeek quedó invalidado por el propio board (inventó datos de marca presentados como firmados: violación de la regla 7) y NO forma parte del estándar; su arquitectura se aprovechó por injertos declarados.

**Validador:** antes de despachar, todo paquete pasa por `~/workspace/contexto-completo-prompts/validar_paquete.py` (lista de comprobaciones S1–S28 en la Parte V de esta enmienda); sin paquete válido no hay despacho.

## PARTE I — LAS NUEVE REGLAS, REDACCIÓN FIRMADA

**Regla 1 — Criterio de éxito y método, antes que el prompt.**
«Antes de escribir el prompt, se fijan por escrito: (a) el criterio de éxito en 1–2 frases, cada una con al menos 1 magnitud comprobable (conteo, longitud, presencia/ausencia de un elemento nombrado, formato parseable); y (b) el método de comprobación que se aplicará a la salida (checklist de N ítems, test ejecutable, o comparación contra 1 ejemplo aprobado identificado por nombre). Si (a) o (b) no se pueden escribir, el prompt no se envía.»

**Regla 2 — Un prompt, un entregable; cadena cuando hay varios.**
«Un prompt, un entregable nombrado en 1 frase. Si el encargo exige 2 o más entregables, se descompone en una cadena de prompts numerados (paso 1 de N), donde cada paso declara: su único entregable, qué salida del paso anterior consume (citada por nombre), y su propio criterio de éxito según la regla 1. Prohibido: 2 verbos de producción distintos apuntando a 2 entregables distintos dentro de un mismo prompt.»

**Regla 3 — Contexto estructurado: orden por tipo de bloque y duplicación en contexto largo.**
«El paquete usa un solo sistema de delimitación en todo el envío (etiquetas XML o encabezados Markdown, nunca mezclados). Orden obligatorio: (a) instrucciones y criterio de éxito al principio; (b) documentos de referencia etiquetados con nombre y fuente en el bloque central; (c) ejemplos; (d) al final, repetición literal de las restricciones medibles y del formato de salida (recap) y la consulta/tarea concreta como último bloque. En contexto largo (≥4.000 palabras de material o >20.000 tokens), las instrucciones críticas se duplican: al principio y en el recap final. Ningún dato del que dependa una decisión puede aparecer únicamente en el tercio central del paquete. Piso para modelos menores o ventanas efectivas <8.000 tokens (versión 3-MIN): el mismo orden en 4 bloques etiquetados `<instrucciones>`, `<documentos>`, `<ejemplos>`, `<consulta>`, sin duplicación. **El piso 3-MIN solo existe si el paquete declara la cadena literal "PISO 3-MIN:" seguida del motivo (ventana efectiva <8.000 tokens o modelo destino nombrado). En ese piso, el recap se pliega dentro del bloque `<consulta>` como último párrafo, marcado "RECAP:". Sin esa declaración, rige el régimen general con duplicación.**»

**Regla 4 — Cada regla lleva su porqué, breve y causal.**
«Cada regla lleva su porqué en la misma línea o en la línea siguiente, en ≤25 palabras, formulado como causa→efecto verificable. Prohibido: porqués de ≥2 frases, porqués que repiten la regla con otras palabras, y porqués apelando a autoridad sin efecto nombrado. (El tope de 25 palabras es aporte del board; el research sostiene el principio, no la cifra.)»

**Regla 5 — Ejemplos: obligatorios, con condiciones y 2 exenciones declaradas.**
«Todo prompt de producción incluye de 2 a 5 pares entrada→salida, salvo exención declarada (abajo). Condiciones: (a) formato idéntico entre sí y con el formato de salida exigido (mismas etiquetas, separadores y orden de campos); (b) diversidad: ningún par es paráfrasis de otro, y al menos 1 par es un caso borde nombrado como tal (dato faltante, entrada en el límite de una restricción, o conflicto entre dos reglas); (c) muestran el patrón a seguir, no el antipatrón; el antipatrón, si se necesita, va en las prohibiciones de la regla 6, nombrado; **(d) etiquetado idéntico en todos los pares (mismas etiquetas de entrada y de salida)**. Exenciones, declaradas por escrito en el propio prompt: (i) la salida está fijada por un esquema formal adjunto (JSON Schema o equivalente) incluido íntegro; (ii) el encargo es continuación/edición de un artefacto existente que ya actúa como ejemplo y se adjunta íntegro.»

**Regla 6 — Restricciones medibles en 3 formas; defaults prohibidos por nombre.**
«Toda restricción se expresa en 1 de estas 3 formas, sin excepción: (a) número con unidad y comparador (≤, ≥, rango); (b) nombre propio de lo permitido o de lo prohibido (tipografía, hex, formato, término); (c) alternativa positiva que sustituye al default. Forma por defecto: la positiva (c). La prohibición nominal (b en negativo) se usa solo cuando nombra un default concreto y frecuente del modelo, y va siempre acompañada de su alternativa positiva. Prohibido: cualquier adjetivo evaluativo (bonito, breve, profesional, moderno, impactante, elegante) que no vaya seguido, en la misma frase, de su traducción a (a), (b) o (c). Los defaults de cada dominio se mantienen en el Catálogo Vivo (M1). **La lista cerrada de adjetivos evaluativos vive como anexo versionado del script (S26) y se indexa en el Catálogo Vivo M1.**»

**Regla 7 — Régimen de conocimiento declarado en 3 vías y cita literal.**
«Todo prompt declara su régimen de conocimiento, escrito literalmente, en 1 de 3 formas: (a) RÉGIMEN CERRADO: "Usa solo el material incluido en este paquete para datos y hechos. Cita la fuente (nombre del documento y fragmento literal) antes de usar cada dato. Si un dato necesario no está en el paquete, escribe 'no proporcionado' en su lugar y continúa sin él; no lo estimes ni lo completes." (b) RÉGIMEN ABIERTO DECLARADO: "Puedes usar conocimiento fuera del paquete solo para [ámbito nombrado en ≤10 palabras]; todo dato de ese ámbito lleva la marca (needs verification) y se lista al final en una sección separada de lo que sí viene del paquete." (c) RÉGIMEN DE HERRAMIENTAS: "Para [ámbito nombrado] usa [herramienta nombrada]; cita la fuente que la herramienta devuelva y marca el dato (needs verification)." Sin declaración de régimen, el prompt no se envía. **Formato de cita firmado (D3-A): nombre del documento + fragmento literal entrecomillado; la sección o el ID de párrafo son localizadores auxiliares permitidos; el número de línea está prohibido como localizador único. Si se declara RÉGIMEN CERRADO, el envío es inválido si no contiene al menos 1 documento en referencias (T1).**»

**Regla 8 — Autoverificación en 3 pasos, con los 5 ejes de OpenAI como categorías.**
«El prompt cierra con una autoverificación en 3 pasos, en este orden: (1) verifica la salida ítem por ítem contra la checklist de aceptación derivada de la regla 1 (máximo 7 ítems, agrupados bajo los 5 ejes de OpenAI: Exactitud, Completitud, Formato, Tono, Supuestos; cada ítem con veredicto cumple/no cumple y, si no cumple, la corrección aplicada antes de entregar); (2) lista solo los supuestos que cumplan esta prueba: "si este supuesto fuera falso, el entregable cambiaría en [aspecto nombrado]" — máximo 5; los demás no se listan; (3) si algún ítem de (1) no se puede cumplir con el material dado, entrégalo igualmente, marca el ítem como NO CUMPLIDO en la primera línea de la respuesta y nombra el dato faltante — prohibido sustituirlo por una invención (regla 7) o por silencio.»

**Regla 9 — Completo no es amontonado: prueba de poda y presupuesto declarado.**
«Completo = el conjunto más pequeño que elimina las decisiones al azar. Prueba de poda, aplicada a cada bloque del paquete antes de enviar: un bloque se queda solo si supera 1 de estas 2 preguntas con respuesta nombrable en ≤10 palabras: (a) "¿qué decisión tomaría el modelo al azar si quito este bloque?"; (b) "¿qué error concreto, ya ocurrido o citado en el research, reaparece si lo quito?". Si ninguna respuesta se puede nombrar, el bloque se retira o se mueve a un anexo declarado como no vinculante. Cada bloque declara su tamaño aproximado y su % del tope del canal destino; si 1 solo bloque supera el 50 % del tope, se justifica en 1 línea contra la prueba de poda o se parte. El tamaño total respeta el tope del canal (Groq ≤23.000 B · Cloudflare/Z.ai 28.000 B · Grok 28.000–30.000 caracteres); si el paquete íntegro supera el tope, se parte en bloques numerados declarados, nunca se elimina contenido que superó la prueba de poda.»

## PARTE II — REGLAS NUEVAS FIRMADAS

**Regla 10 — Acuse y reformulación en 2 fases: compuerta, no cortesía.** [Técnica de practicantes (Rephrase and Respond) con equivalente oficial parcial; no es prescripción oficial de ningún proveedor]
«Todo encargo a otra IA se emite en 2 fases. Fase 1 (única respuesta permitida): la IA receptora devuelve (a) acuse listando las piezas recibidas por nombre; (b) reformulación en ≤150 palabras del entregable único (regla 2), del criterio de éxito (regla 1), del régimen de conocimiento (regla 7) y del fuera de alcance; (c) lista de huecos: datos exigidos por el paquete y no recibidos; (d) preguntas solo si un hueco impide producir — máximo 3. En paquetes grandes (>15.000 tokens), el acuse usa además la checklist de 7 campos (recibido, reformulación, restricciones clave, fuera de alcance, supuestos, preguntas, confirmación). Fase 2: Jarvis confirma o reenvía lo faltante, y solo entonces la IA produce. Exención: encargos cuyo paquete es de ≤500 palabras con entregable de formato fijo ya usado ≥3 veces sin desviación pueden declarar "fase única" por escrito, **citando la cadena "PLANTILLA: <nombre> v<n>" de una plantilla que haya superado la regla 11 (T2)**.»

**Regla 11 — Plan de iteración declarado.**
«Todo encargo declara, antes de la primera producción, su plan de iteración en 3 datos: (a) número de rondas previstas: 2–3; (b) unidad de cambio por ronda: 1 variable nombrada por ronda (contexto, ejemplos, restricción, formato o alcance — nunca 2 en la misma ronda); (c) registro: cada ronda anota qué variable cambió, en qué dirección medible, y el veredicto contra el criterio de la regla 1 (mejor / igual / peor en el ítem nombrado). Si tras la ronda 3 el mismo ítem de la checklist sigue en "no cumple", se detiene la iteración sobre el prompt y se revisa el paquete (reglas 3 y 9) o el criterio (regla 1): prohibido seguir ajustando adjetivos.»

**Régimen único de rondas (B1, 2026-12-04; sede: `board_interno`):** toda deliberación entre pares que este estándar convoque (board, mini board, consultas juez↔director) corre con **máximo 3 rondas** y escalada al cerrar la tercera sin acuerdo. La parada en la 3ª de la regla 11 ES la aplicación de este régimen al ajuste de prompts, no un régimen aparte; quedan derogadas en este corpus las formulaciones «sin tope» y «2 firmes». El bucle constructor/árbitro del gauntlet no es deliberación entre pares: corre hasta superar el listón y no consume estas rondas.

**Regla 12 — Altitud declarada por prompt.**
«Cada prompt declara 1 altitud: ALTA (dirección: propone opciones para elegir), MEDIA (especificación ejecutable: implementa la spec dada) o BAJA (ejecución exacta: parámetros y formato cerrados). Prohibido mezclar altitudes sin declarar dentro de un mismo prompt; un encargo puede encadenar prompts de altitudes distintas, declaradas por paso (regla 2).»

## PARTE III — MECANISMOS FIRMADOS (M1–M15 y apéndices)

- **M1 · Catálogo Vivo de defaults prohibidos por dominio.** Tabla por dominio: default frecuente / rasgo medible por el que se reconoce / alternativa positiva obligatoria. Se alimenta SOLO de entregables rechazados por Sergio, 1 fila por rechazo. **Las alternativas positivas son técnicas, no adjetivadas (T3). El anexo de adjetivos de la regla 6 se indexa en este catálogo (G1).** La «cláusula anti-convergencia» genérica queda rechazada como redacción; su sustancia vive en este catálogo.
- **M2 · Plantilla maestra como checklist de completitud.** 12 secciones (metadatos · rol y objetivo · criterio de éxito · contexto · referencias · instrucciones · restricciones y prohibiciones · ejemplos · formato de salida · régimen · acuse · autoverificación y recap) como CHECKLIST de verificación; el envío incluye solo las secciones con contenido que supera la prueba de poda (regla 9).
- **M3 · Formato de salida doble: declarativo + completion inicial.** Con salida de formato fijo, el prompt da además el inicio exacto de la salida con «continúa exactamente en este formato». En salidas creativas abiertas se declara «sin completion».
- **M4 · Referencias etiquetadas con 2 listas.** Todo material de referencia se adjunta o deposita, etiquetado con nombre/tipo/fuente. En imagen y video: qué se toma (≥2 rasgos) y qué debe diferir (≥2 rasgos) por referencia.
- **M5 · Ficha de decisión previa de 6 campos.** Entregable único / destinatario final nombrado / criterio de éxito / régimen / tope del canal / ejemplos elegidos por nombre. Campo vacío = no se redacta. La ficha declara además el conteo de huecos (cruce S22).
- **M6 · Banco de ejemplos versionado.** 1 carpeta por tipo de encargo con pares aprobados, fecha y origen; la regla 5 se cumple seleccionando del banco.
- **M7 · Línea fija de hueco.** «DATO NO DEFINIDO: [nombre]. NO LO INVENTES. Si lo necesitas, escribe "no proporcionado" y continúa.» Nº de huecos reales = nº de líneas DATO NO DEFINIDO.
- **M8 · Prompt de juez separado (optativo).** Cuando el canal lo permite, segundo envío de evaluación; nunca la autoevaluación del productor como veredicto final. Si el canal no permite 2 envíos, manda la regla 8.
- **M9 · Versión y diff en encargos repetidos.** Toda plantilla repetida lleva número de versión; cada uso registra en ≤5 líneas qué cambió y qué fallo lo motivó.
- **M10 · Especificación por capas con orden fijo por modalidad.** Lista cerrada de capas por modalidad en orden de impacto decreciente; cada capa se cubre o se declara «no aplica porque…» en ≤10 palabras.
- **M11 · Cláusula de parada por contradicción interna.** 1 línea en todo paquete: «Si dos instrucciones de este paquete se contradicen, no elijas una en silencio: detente, nombra ambas citándolas, y pide resolución.»
- **M12 · Longitud controlada por estructura.** Todo tope de longitud va acompañado de su descomposición estructural.
- **M13 · Persona técnica con sesgo de decisión.** El rol nombra el sesgo de decisión verificable en la salida. Las variables de estilo 1–10 viven SOLO aquí como declaración de intención (D5-B), subordinadas a los rasgos contables.
- **M14 · Cadena de pensamiento breve, solo donde el razonamiento es el riesgo.** En código, cálculo y decisiones encadenadas; no es obligación universal.
- **M15 · Bloque reutilizable de valores de marca.** Módulo versionado que se inyecta (con M9: versión y hash o fecha); no se reescribe por encargo.
- **M-B5 · Doble escritura en instrucciones críticas (D9-B).** Obligatoria SOLO para instrucciones críticas: la instrucción crítica se escribe como orden y como fragmento de cumplimiento, reutilizando los pares de la regla 5, sin tokens nuevos. Fuera de instrucciones críticas, es práctica recomendada.
- **Apéndices de dominio:** audio por parámetros acústicos contables (idioma y variante, velocidad en palabras por minuto, pausas en segundos, tempo en BPM, instrumentación por nombre, texto literal entrecomillado); código con el test antes que la función (comportamiento numerado, ≥3 casos borde, tests/criterios ejecutables, entorno nombrado, archivos por nombre).
- **Rechazadas con motivo:** la doble escritura como obligación universal (queda acotada en M-B5) · las variables 1–10 como medida (quedan como intención en M13, D5-B) · la cláusula anti-convergencia como texto libre (absorbida por M1) · el bloque BH de Cohere como aporte (duplica reglas vigentes; su contenido queda como recordatorio en la plantilla M2).

## PARTE IV — ESTÁNDAR DE PROMPT DE VIDEO CINEMATOGRÁFICO (firmado, nivel único D4-A)

Los 15 campos obligatorios (nivel de detalle: el valor debe poder copiarse a una hoja de rodaje sin hacer ninguna pregunta adicional; un campo que no aplique se declara «no aplica» con su motivo en ≤10 palabras, nunca se deja en blanco):
1. **Entregable y especificación técnica** — duración total en segundos (único o rango ≤±2 s), relación de aspecto, resolución objetivo, fps (24 para registro cinematográfico), nº de planos con duración de cada uno (la suma iguala el total), si lleva audio/voz o solo imagen. Cuando el destino es un archivo entregable, se añaden códec, bitrate y espacio de color.
2. **Propósito y audiencia** — uso (canal y contexto de exhibición nombrados) y audiencia en ≤15 palabras con 1 rasgo que afecte decisiones visuales.
3. **Logline visual** — la acción completa en 1 frase de ≤30 palabras (sujeto, acción, desenlace visual); es el criterio de éxito del video.
4. **Sujetos** — por sujeto: identidad concreta (edad en rango ≤5 años, vestimenta por prenda y color, 2–3 rasgos distintivos) y consistencia exigida entre planos, declarada por número de plano.
5. **Entorno y época** — lugar con especificidad de dirección visual, 3–5 elementos que deben aparecer, 2 que no deben aparecer, hora del día, estación, época.
6. **Desglose plano por plano** — por plano: tipo de plano, ángulo y altura, movimiento de cámara con velocidad y trayectoria, acción del sujeto con inicio y fin, duración en segundos. Se presenta en tabla de columnas fijas.
7. **Óptica y profundidad** — distancia focal equivalente y apertura equivalente por plano o rango, y qué queda enfocado. **Regla doble (D6-A, formalización G2): siempre el valor literal seguido del efecto visible entre paréntesis** («50 mm, f/2.8 (sujeto nítido, fondo con desenfoque progresivo)»); si el motor no acepta parámetros literales, el efecto se declara como instrucción.
8. **Iluminación** — por plano o bloque: fuente principal nombrada, dirección, temperatura en Kelvin o su traducción visible, contraste medible (ratio o pasos de exposición), prohibiciones lumínicas concretas.
9. **Paleta y acabado** — 3–5 colores dominantes con nombre y hex cuando el destino lo admite; saturación relativa medida o traducida; textura de imagen (grano/limpio/halación); 1–2 referencias de acabado nombradas por título o por rasgos cerrados — nunca «estilo cinematográfico» a secas. En pipelines de postproducción, valores de gradación por plano (LUT/CDL) como nivel opcional declarado.
10. **Ritmo y transiciones** — tipo de corte entre cada par de planos, duración media por plano, plano de mayor duración identificado como clímax visual.
11. **Sonido** — 3 subcampos separados: música (duración, tempo BPM en rango ≤20, instrumentación por nombre, entradas/salidas) o «sin música» literal; ambiente/diseño por plano con nivel relativo; voz: «sin voz» literal o locución con texto íntegro entrecomillado, idioma, nº de voces, velocidad en palabras por minuto. Cuando hay mezcla externa, diseño por pistas/stems con marcas de tiempo.
12. **Texto en pantalla** — «sin texto en pantalla» literal, o por cada texto: contenido íntegro entrecomillado, aparición en segundos, duración, posición, tipografía por nombre o rasgos cerrados. Todo texto no declarado está prohibido por defecto.
13. **Prohibiciones nominales** — lista cerrada de defaults a evitar, cada uno nombrado y con su alternativa positiva al lado (regla 6; se alimenta del Catálogo Vivo M1).
14. **Referencias adjuntas y su uso** — cada referencia nombrada con las 2 listas de M4 (qué se toma / qué debe diferir, ≥2 rasgos por lista).
15. **Criterios de aceptación del video** — checklist de ≤7 ítems verificables sobre el resultado (duración ±2 s, nº de planos exacto, consistencia de sujetos, paleta presente, prohibiciones ausentes), que alimentan la regla 8 y la regla 11. **Redacción honesta (D7-A): los cambios entre versiones se piden por plano y por segundo; el motor regenerará el video completo; la checklist verifica que solo lo pedido cambió.**

El ejemplo oficial íntegro (asiento Claude: almacén de distribución en Lima, 30 s, 4 planos, bucle para cabecera web, sin datos inventados) se reproduce en el Anexo de esta lista y en la enmienda de la skill.

## PARTE V — LISTA DE COMPROBACIONES DEL SCRIPT (firmada, campo por campo)

Principio rector (S25/S27): el script corre en **MODO PAQUETE** (antes de despachar) y **MODO ACUSE** (sobre la respuesta). Rechaza (exit ≠ 0) solo por condiciones mecánicamente decidibles; lo que exige juicio semántico baja a AVISO (exit 0 con warning) y al árbitro. Ninguna comprobación de MODO ACUSE rechaza un paquete. La lista cerrada de adjetivos vive como anexo versionado del script (S26).

- **S1** [PAQUETE · rechazo] Las 10 piezas presentes, comprobadas contra la tabla de equivalencia cerrada pieza↔sección entre las 10 piezas y las 12 secciones de M2; pieza sin sección equivalente es error de la skill y se reporta como tal.
- **S2** [PAQUETE · rechazo] Criterio de éxito con ≥1 magnitud comprobable y método de comprobación nombrado. «Magnitud comprobable» = token que case con (a) número + unidad de la lista cerrada (s, ms, palabras, caracteres, tokens, %, ítems, planos, KB, B, hex de 6 dígitos), (b) comparador (≤, ≥, <, >, =, ±) seguido de número, o (c) «presencia de:» / «ausencia de:» seguido de un nombre.
- **S3** [PAQUETE · rechazo por ausencia; AVISO por fondo vía S27] Exactamente 1 línea «ENTREGABLE:» o, por paso de cadena, la cadena «CADENA: paso <i> de <N>» con su «ENTREGABLE:» por paso.
- **S4** [PAQUETE · rechazo] Orden de bloques de la regla 3 y delimitación única: si se usan etiquetas XML, rechazo si aparece un encabezado Markdown de nivel 1–2 fuera de bloque de código, y viceversa; lista cerrada de etiquetas válidas = la de la plantilla M2. En contexto largo (umbral D8), bloque final cuya primera línea sea «RECAP:» conteniendo el formato de salida, y la consulta/tarea como último bloque.
- **S5** [PAQUETE · rechazo] Régimen declarado con 1 de las 3 cadenas literales de la regla 7.
- **S6** [PAQUETE · rechazo por ausencia; AVISO por diversidad vía S27] De 2 a 5 pares con la cadena «CASO BORDE:» en ≥1 par y etiquetado idéntico entre pares, o exención declarada (i)/(ii). La diversidad entre pares no es comprobable mecánicamente: aviso permanente.
- **S7** [PAQUETE · rechazo] Ningún adjetivo de la lista cerrada versionada (S26) en una línea de restricción sin que la misma línea contenga una forma (a), (b) o (c) de la regla 6 según las formas de S2. Adjetivo fuera de la lista = aviso.
- **S8/S22** [PAQUETE · rechazo] Igualdad de conteos: nº de huecos declarados en la ficha M5 = nº de líneas «DATO NO DEFINIDO:», cada una con un nombre entre corchetes no vacío.
- **S9** [PAQUETE · rechazo] Formato de acuse de la regla 10 incluido, o exención «FASE ÚNICA» que cite «PLANTILLA: <nombre> v<n>» existente en el registro de versiones de la skill (T2).
- **S10** [PAQUETE presencia · rechazo / ACUSE ejecución] En el paquete: presencia de la instrucción de autoverificación al cierre con checklist de ≤7 ítems numerados. Su ejecución se comprueba en MODO ACUSE, nunca como rechazo del paquete.
- **S11** [PAQUETE · rechazo] Plan de iteración (rondas, unidad de cambio, registro) y altitud declarada, por conteo de campos presentes.
- **S12** [PAQUETE · rechazo] Tamaño ≤ tope del proveedor destino declarado; si lo supera, partición en bloques numerados consecutivos 1..N sin huecos ni duplicados.
- **S13** [PAQUETE · rechazo] Si el encargo es de video: (a) los 15 encabezados de campo presentes, o «NO APLICA:» + motivo de ≤10 palabras por campo; (b) la suma de duraciones por plano iguala la duración total declarada con tolerancia ±2 s; (c) logline ≤30 palabras y audiencia ≤15 palabras; (d) el campo 12 contiene «sin texto en pantalla» o ≥1 texto entrecomillado; (e) el campo 15 contiene ≤7 ítems numerados.
- **S14** [PAQUETE · rechazo] Superado el umbral D8, toda línea marcada «CRÍTICA:» en el bloque inicial reaparece literalmente (igualdad tras normalizar espacios) en el bloque RECAP final.
- **S15** FUERA como ítem propio — su contenido se funde en S23.
- **S16** [PAQUETE · rechazo] Por cada referencia declarada, 2 listas «SE TOMA:» y «DIFIERE:» con ≥2 ítems numerados cada una; sin referencias, la cadena literal «SIN REFERENCIAS» satisface la comprobación.
- **S17** [PAQUETE · rechazo] La cláusula de parada de M11 («Si dos instrucciones de este paquete se contradicen») presente exactamente 1 vez.
- **S18** [PAQUETE · rechazo] Todo tope de longitud acompañado, en la misma línea o la siguiente, de una línea «DESCOMPOSICIÓN:» con su descomposición estructural (M12). La suficiencia de la descomposición es aviso.
- **S19** [PAQUETE · rechazo] Todo bloque reutilizable declara «VERSIÓN: <nombre> v<n>» y al menos uno de «HASH:» o «FECHA:».
- **S20** [PAQUETE · rechazo] Campo de altitud presente en el prompt y, en cadena, en cada paso declarado (conteo contra el nº de pasos de S3).
- **S21** [PAQUETE · rechazo donde el marcador aparece] Toda línea que empiece por «PORQUÉ:» contiene ≤25 palabras tras el marcador. Sin marcador, la existencia de un porqué por regla pasa a aviso.
- **S23** [PAQUETE · rechazo; incluye la fusión de S15] Toda cita lleva nombre del documento y fragmento literal entrecomillado; sección o ID de párrafo solo como auxiliares; ninguna cita puede consistir solo en docid o número de línea.
- **S24** [PAQUETE · rechazo] La instrucción de autoverificación contiene literalmente los 5 nombres de eje: Exactitud, Completitud, Formato, Tono, Supuestos.
- **S25** [estructural] El validador corre en MODO PAQUETE y MODO ACUSE; cada comprobación declara su modo.
- **S26** [estructural] La lista cerrada de adjetivos evaluativos vive como anexo versionado del script; arranca con los 6 de la regla 6 (bonito, breve, profesional, moderno, impactante, elegante) y solo crece por decisión registrada; se indexa en el Catálogo Vivo M1 (G1).
- **S27** [estructural] «Formato idéntico» de ejemplos y «un solo entregable» se comprueban como forma con AVISO, no con rechazo; la ausencia del marcador estructural sí rechaza (S3/S6).
- **S28** [PAQUETE · rechazo; nace de la corrección T1 aprobada en ronda B] Si el paquete declara «RÉGIMEN CERRADO», debe contener al menos 1 documento en la sección de referencias/materiales.


## Ejemplo oficial íntegro (asiento Claude, firmado como demostración del estándar de video)

- El ejemplo íntegro vive como anexo del expediente que firmó el estándar: `~/workspace/research_notes/como-hacer-un-prompt-contexto-completo-20261204-0627/board/anexo-ejemplo-video-oficial.md` (movido el 2026-12-04, ejecución A12). La norma son los 15 campos de este cuerpo; el ejemplo no añade ninguna obligación.
