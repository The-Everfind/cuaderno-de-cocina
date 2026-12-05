# Artículo excelente — estándar de producción y auditoría de toda pieza de revista

Estándar único de la casa para producir y auditar el titular, la foto y el texto de una pieza de revista: 42 criterios verificables (13 de titular, 12 de foto, 17 de texto), cada uno con su método de comprobación, su nivel (bloqueante o de calidad) y su línea literal de dictamen. Úsala al producir cualquier pieza — Jarvis aplica cada criterio AL GENERAR, antes de armar el kit — y al auditarla — el árbitro juzga cada criterio POR SU NOMBRE, binario PASA/NO PASA. P. ej. «produce la pieza con el estándar de artículo excelente» o «audita el kit contra las tres checklists». NO usar para piezas que no sean de revista (software, documentos, mensajes: rige `arbitro_universal` con la rúbrica de su dominio), ni como impresión global de calidad: sin veredicto por criterio no hay dictamen.

Diseño fijado por Sergio (2026-11-28, llamada en el chat News Letter: «Haz un research… Y eso va a ser tu skill» · «También para ti. Porque tú eres la que lo generas. Si nace bien, seguirá bien» · «Ningún paso se puede saltar. Ninguno.»), construido sobre los tres research de la casa del 2026-11-28/29: titular (`~/workspace/research_notes/cualidades-titular-prensa-20261129-0214/report.md`), foto (`~/workspace/research_notes/foto-que-narra-noticia-20261129-0217/report.md`) y texto (`~/workspace/research_notes/formato-texto-articulo-excelente-20261129-0220/report.md`). Esta skill destila sus checklists; los informes quedan como fundamento consultable, no se duplican aquí.

## Doble uso — declarado

- **(a) PRODUCCIÓN.** Jarvis aplica cada criterio de las tres checklists **al generar** la pieza — al redactar el titular, al elegir y encuadrar la foto, al narrar el texto — **antes** de armar el kit. La pieza nace cumpliendo; la auditoría confirma, no rescata. Un criterio que no se puede cumplir en producción se resuelve en producción (otro titular, otra foto, otra estructura), no se traslada como deuda al árbitro.
- **(b) AUDITORÍA.** El árbitro (régimen de `arbitro_universal`: juez independiente, capa determinista primero, tope de 3 rondas) juzga **cada criterio por su nombre**, binario **PASA / NO PASA**, con evidencia citada. Prohibidas las impresiones globales («buen titular», «foto correcta») y las escalas como compuerta: un criterio sin línea de dictamen propia se considera **no juzgado**, y un criterio no juzgado bloquea la certificación igual que un NO PASA.
- **Ningún paso se puede saltar** (orden de Sergio): ni en producción ni en auditoría. La única salida de un criterio es «NO APLICA» con justificación de género escrita en el dictamen (p. ej. TEXTO-04 en una nota de agencia); el silencio no es una salida.

## Niveles y regla general de dictamen

- **BLOQUEANTE:** un solo NO PASA y la pieza no sale, aunque todo lo demás pase. Son: titular 01–04, foto 01–04 (líneas rojas), texto 13–15 (eliminatorios) y texto 17 (siglas y términos explicados — el lector no sabe nada).
- **CALIDAD:** los demás criterios alimentan el dictamen por bloques (abajo). Un NO PASA de calidad no se «compensa» con aciertos en otros criterios: se corrige donde falló y se re-audita, según el bucle de `arbitro_universal`.
- El pase final es el AND de los tres bloques, computado sobre las líneas de dictamen — nunca declarado de palabra.

## Bloque 1 — TITULAR (13 criterios)

Fundamento, en breve: *Libro de estilo de El País* §§3.1–3.9 (fidelidad, una idea, ≤13 palabras, sin sensacionalismo ni incertidumbre disfrazada); Reuters *Handbook* (activa, presente, una idea nítida, lugar y actor explícitos); FundéuRAE, *Manual de español urgente* (gerundio, pasiva, signos); Shulman, Markowitz & Rogers, *Science Advances* 2024 (simplicidad); Aubin Le Quéré & Matias 2025 y Loewenstein 1994 (brecha de curiosidad con concreción óptima); «a headline is a promise» (*Washington Post*/Stahl) y Ecker et al. 2014 (el titular engañoso sesga aunque se lea el cuerpo); Gabielkov et al. 2016 (el 59 % de lo compartido nunca se clica: el titular viaja solo); Chartbeat (testar alternativas, no formular).

| # | Criterio | Cómo se comprueba (una línea) | Nivel |
|---|---|---|---|
| 01 | **FIDELIDAD** | Subrayar cada afirmación del titular y localizar su prueba en el cuerpo, con esa certeza y esa magnitud; lo que no está, fuera | BLOQUEANTE |
| 02 | **ATRIBUCIÓN** | Toda acusación, previsión o juicio lleva su fuente en el titular («según…», «la Fiscalía…») o baja a hecho atribuido; prohibido «podría / al parecer» sin atribuir | BLOQUEANTE |
| 03 | **GÉNERO CORRECTO** | El registro del titular (informativo / interpretativo / opinión) coincide con el de la pieza y va etiquetado; gramática de opinión en una noticia = NO PASA | BLOQUEANTE |
| 04 | **AUTOSUFICIENCIA — LECTURA EN FRÍO** | **LA LLAVE (orden de Sergio, 2026-11-28): el titular se juzga SOLO, en una pasada separada, sin el texto, sin la foto y sin ningún contexto.** El juez escribe la paráfrasis que haría un lector que no sabe nada del tema; si algún elemento exige el artículo para entenderse — siglas que el lector común no despliega, fechas sueltas («hasta el 30» sin mes ni hecho), referencias internas, metáforas de redacción — es NO PASA. El titular tiene que tener sentido solo | BLOQUEANTE |
| 05 | **UNA IDEA, VERBO FUERTE** | Una oración, sujeto + verbo dinámico en voz activa y presente (infinitivo si es futuro), en afirmativo; sin verbo comodín, nominalización, pasiva ni gerundio de posterioridad | Calidad |
| 06 | **NOMBRE CONOCIDO ABRE (P11)** | El nombre conocido que vende la noticia (persona, empresa, institución) abre el titular o va en sus primeras palabras; protagonista, lugar y —si es la noticia— cifra, todos exactos. Es el criterio P11 del Prompt Maestro, exigido por la comprobación n.º 12 de `verificar_kit.py` | Calidad |
| 07 | **SIMPLICIDAD** | Palabras comunes, sin jerga ni cultismos innecesarios: un lector no especialista lo entiende en una sola lectura | Calidad |
| 08 | **LONGITUD Y FRONT-LOADING** | ≈6–13 palabras; el dato decisivo en las primeras palabras y visible sin truncar (~50–65 caracteres) | Calidad |
| 09 | **TITULAR-CHISME / BRECHA LEGÍTIMA (P11)** | El gancho es el chisme verificado (el conflicto humano real de la noticia) y la brecha retiene solo el porqué/cómo/desenlace — nunca el hecho, el sujeto ni la magnitud — y el texto la cierra pronto. Es el segundo criterio P11 del Prompt Maestro, exigido por la comprobación n.º 12 | Calidad |
| 10 | **PROMESA CUMPLIDA** | Tras «clic simulado» y relectura: la emoción y el contenido prometidos son los que la pieza produce y prueba; sin sensación de «era solo esto» | Calidad |
| 11 | **SIN SENSACIONALISMO AÑADIDO** | Cada superlativo y adjetivo valorativo se sostiene con un dato comparativo del texto; el léxico negativo es el que el hecho ya contiene, ni uno más | Calidad |
| 12 | **NO REPETICIÓN Y FORMA** | No copia la primera frase ni el subtítulo; sin punto final; signos de apertura y cierre en español; sin partir palabras ni sacrificar la sintaxis | Calidad |
| 13 | **TESTADO, NO FORMULADO** | Si hay datos, se probaron ≥2–3 alternativas realmente distintas y se eligió por lectura comprometida (≥15 s), no solo por CTR; queda el registro del test | Calidad |

**Dictamen del bloque:** 01–03 con un NO PASA → *titular incorrecto, reescribir*. Fallos en 04–08 → *titular débil: no publica hasta corregirlo*. Fallos en 09–11 → *titular tramposo: riesgo de credibilidad*. Fallos solo en 12–13 → *publicable pero mejorable*.

## Bloque 2 — FOTO (12 criterios)

Fundamento, en breve: World Press Photo, *2025 Contest Judging Procedures* (exacta **y** visualmente convincente; no manipulación; pie completo; protección de menores y víctimas); NPPA, *Code of Ethics* (no escenificar, dignidad de sujetos vulnerables); Reuters y AP (no alterar el significado; fórmula de pie quién/qué/dónde/cuándo/por qué); FAPE, Código Deontológico (distinguir fotoperiodismo de fotoilustración; protección reforzada de menores); Poynter/NPPA, estudio de Sara Quinn (la foto profesional recibe +50 % de tiempo de mirada y se comparte el doble; los rostros se miran primero); Nielsen Norman Group (las imágenes decorativas y de stock genérico se ignoran); Cartier-Bresson (momento decisivo: significación del hecho + forma que la expresa).

| # | Criterio | Cómo se comprueba (una línea) | Nivel |
|---|---|---|---|
| 01 | **HECHO REAL** | Protagonista, lugar, objeto o sistema reales de ESTA noticia, identificables, contrastados contra texto, agencia y archivo original; la misma imagen en un banco de stock genérico = sospecha fundada | BLOQUEANTE (línea roja 1) |
| 02 | **NO INTERCAMBIABLE** | Prueba de sustitución: cambiar fecha, ciudad o titular; si la foto «sigue valiendo» para otra noticia del mismo tema, no narra esta | BLOQUEANTE (línea roja 2) |
| 03 | **SIN ESCENIFICACIÓN NI MANIPULACIÓN** | Nada añadido, eliminado, desplazado ni generado (sin relleno IA presentado como foto); poses o recreaciones, declaradas en el pie; ante la duda, archivo tal como salió de cámara | BLOQUEANTE (línea roja 3) |
| 04 | **ÉTICA DE SUJETOS — MENORES Y VÍCTIMAS** | Víctimas no identificables salvo excepción justificada y consentida; ninguna persona ajena presentada como implicada. **Criterio de contexto para menores (decisión de Sergio, 2026-11-29): foto de fuente externa, en contexto público, donde un menor aparece de fondo, no identificable y sin ser el sujeto ni el foco → publicable sin bloqueo; la línea de la casa es no buscar ni destacar a menores; una foto donde un menor es sujeto, foco o identificable no pasa, y se reemplaza; ningún caso dudoso se aprueba por defecto** | BLOQUEANTE (línea roja 4) |
| 05 | **RELATO EN UN VISTAZO** | Test de 3 segundos con alguien ajeno a la noticia: sin leer, cuenta quién hace qué y por qué importa; hay acción o gesto, no solo presencia | Calidad |
| 06 | **MOMENTO, NO POSE** | La foto sugiere qué acaba de pasar o qué va a pasar (antes/después o consecuencia visible); si es retrato o archivo, va etiquetado como tal | Calidad |
| 07 | **PUNTO FOCAL ÚNICO** | Sujeto nombrable en 3 palabras; reducida a miniatura y a gris, el sujeto sigue siendo obvio y nada compite con él | Calidad |
| 08 | **COMPOSICIÓN INTENCIONAL** | Tercios o centrado deliberado; líneas y miradas conducen al sujeto; horizonte y bordes cuidados, sin amputaciones accidentales ni elementos que salen de las cabezas | Calidad |
| 09 | **CAPAS QUE INFORMAN** | El fondo sitúa o escala el hecho, o es limpio; ningún elemento de fondo contradice la escena ni roba la atención sin aportar un dato verdadero | Calidad |
| 10 | **HUMANO/EMOCIÓN O PRUEBA MATERIAL** | Si la noticia es de personas: rostro e interacción de los protagonistas reales, no de modelos. Si es de cosas: el objeto/sistema real, en uso o en su estado real | Calidad |
| 11 | **CONGRUENCIA FOTO–TITULAR–TEXTO–PIE** | Los cuatro dicen lo mismo; el pie responde quién/qué/dónde/cuándo/por qué, atribuye lo no visible y declara archivo, cedida o posado | Calidad |
| 12 | **TÉCNICA Y CRÉDITO** | Resolución efectiva suficiente al tamaño real de reproducción (en la casa: los pisos del Prompt Maestro foto v6), legible en miniatura; crédito de autor/agencia y procedencia trazables | Calidad |

**Dictamen del bloque (con las líneas rojas 01–04 en PASA):** ≥10 de 12 en PASA → **NARRA**. 7–9 → **ACOMPAÑA** (legítima como documento del hecho, etiquetada; no como foto principal de portada). ≤6 → **RELLENA** (no sale). La línea de dictamen del bloque lo declara: «FOTO DICTAMEN: NARRA / ACOMPAÑA / RELLENA» con los criterios fallados nombrados.

### Tope y planes B/C — la foto no detiene la pieza (añadido de Sergio, 2026-11-28)

Publicar es la prioridad, y la foto es el único elemento de la pieza que la producción **no controla**: titular y texto se reescriben hasta cumplir; la foto del hecho existe o no existe. Por eso este bloque — y solo este bloque — tiene tope y planes de relevo; la pieza **no se detiene indefinidamente por la foto**. Si a la hora de la ventana la foto no está lista, sale una pieza de reemplazo con todas las compuertas completas, y en paralelo se busca la foto que calce; la original se publica en cuanto esté lista. El criterio de menores de FOTO-04 no tiene tope ni relevo: una foto que lo incumple no sale, y la pieza sigue por reemplazo:

- **Plan A:** hasta **3 rondas completas de búsqueda** (Paso 0 y fuentes de la casa) de una foto que cumpla los 12 criterios con dictamen **NARRA**.
- **Plan B (tope alcanzado):** se publica con **la mejor foto REAL del actor, sistema u objeto de la noticia** disponible — foto del sujeto real, no stock genérico — que supere las líneas rojas inviolables, con **pie honesto que declara su condición** (archivo, contexto, fecha) cuando aplique. El dictamen registra la línea **«FOTO PLAN B»** y nombra qué criterios de calidad quedan por debajo del estándar; el dictamen del bloque baja a ACOMPAÑA en consecuencia, sin disimularlo.
- **Plan C (sede única del nombre, desambiguación L-03 del Board Interno, 2026-12-04):** **ilustración creada a partir de una foto real del sujeto de la noticia** (idea del propio Sergio), **rotulada como ilustración en el pie** — jamás presentada como fotografía. El dictamen registra «FOTO PLAN C» y la procedencia de la foto base. **Alcance residual declarado: SOLO piezas que NO son noticia de TBP/ABP; para noticias TBP/ABP este Plan C está PROHIBIDO (ver la línea de prohibición inmediata siguiente).** Este es el único «Plan C» de la casa: los demás usos históricos del nombre quedan renombrados — el de los cuerpos de caza pasa a llamarse «cierre degradado de caza» y el de la pata del panel, «cierre sin barrido del panel».
- **Invariables en los tres planes:** el criterio **03** (sin escenificación ni manipulación) y el criterio **04** (ética de menores y víctimas, incluida la regla de la casa sobre menores) **no se relajan nunca**; tampoco se relaja ningún criterio de los bloques de titular ni de texto. El tope es solo para la foto, porque es lo único que no depende de la producción. Sin foto que supere las invariables ni siquiera en Plan C, la pieza no sale con imagen falsa: se escala con la causa, como cualquier bloqueo sin ruta.
- **PROHIBIDA LA TARJETA DE TEXTO ILUSTRADA (orden directa de Sergio, 2026-12-04; supersede al Plan C para las piezas de noticia de TBP/ABP):** ninguna pieza sale con una «ilustración rotulada» o tarjeta de texto como imagen — ni en la página, ni en el perfil, ni en la web. Si no hay foto REAL que narre la noticia (Plan A o Plan B), la pieza NO se publica y el bloqueo se reporta en el acto con su causa. Precedente: el 2026-12-04 Sergio borró en vivo tres piezas publicadas con tarjeta ilustrada (OpenAI eval awareness, Huang Senado/contrabando, Anthropic récord/Nasdaq-100) y ordenó republicarlas con foto real; es la segunda falla de la compuerta de foto en dos días (el 2026-12-03, el encuadre del Berlaymont). La doble visión APTO no basta: la foto debe ser fotografía real del hecho o de su protagonista, y el frente que publica la mira antes de salir.

## Bloque 3 — TEXTO (17 criterios)

Fundamento, en breve: Purdue OWL, *Writing Leads* (entradilla de 25–30 palabras, rara vez >40; el lead es una promesa); Nieman Storyboard/Harvard y Ken Wells (el *nut graf*: de qué trata, por qué importa, por qué ahora); Roy Peter Clark, Poynter (párrafo = unidad de pensamiento; «monedas de oro»; escalera de la abstracción; cierres que cierran la caja); Chip Scanlan, Poynter (el cierre es tan importante como el lead; la cita final por reflejo es un cliché); Nielsen Norman Group (abandono en 10–20 s; patrón en F); Chartbeat (el abandono se concentra al principio); Pew Research Center con Parse.ly (el formato largo bien construido duplica el tiempo comprometido: la estructura retiene, no la longitud); Kovach & Rosenstiel (la disciplina de verificación separa el periodismo de la propaganda); Reuters y *El País* (atribución con fuente nombrada, exactitud antes que velocidad, géneros diferenciados); Grijelmo (la entradilla no es resumen ni agenda; «un lector no cree en un periodista que escriba con errores»).

| # | Criterio | Cómo se comprueba (una línea) | Nivel |
|---|---|---|---|
| 01 | **PROMESA EN 10 SEGUNDOS** | Titular + entradilla, leídos solos, dicen qué pasó o qué cambia, a quién afecta y por qué ahora | Calidad |
| 02 | **ENTRADILLA EN MEDIDA Y EN ACTIVO** | ≤ ~40 palabras (ideal 25–30), 1–2 frases, sujeto-verbo-hecho temprano; no abre con adverbio, circunstancial ni cita | Calidad |
| 03 | **NADA ESENCIAL ENTERRADO** | El hecho/significado principal está en el párrafo 1 (noticia) o enunciado en el *nut graf* antes del párrafo ~5 (narrativa) | Calidad |
| 04 | **TIPO DE LEAD ADECUADO** | Directo en noticia dura; narrativo/de escena solo si la anécdota es representativa y su sentido se explica enseguida; contraste solo con mitades comparables | Calidad |
| 05 | **NUT GRAF LOCALIZABLE** | El auditor subraya el párrafo que dice de qué trata la pieza, por qué importa, por qué ahora y con qué prueba inicial; si no puede señalarlo, no existe | Calidad |
| 06 | **ESTRUCTURA COHERENTE** | Pirámide invertida, narrativa o reloj de arena, identificable y sostenida; cortada una noticia en su último tercio, sigue entendiéndose; si es narrativa, hay giro tras el ancla informativa | Calidad |
| 07 | **CADA PÁRRAFO GANA EL SIGUIENTE** | Ningún párrafo puede quitarse sin pérdida; al menos una «moneda» (dato, escena, cita, revelación) por bloque; intertítulos que enuncian novedad, no etiquetas | Calidad |
| 08 | **CONTEXTO EN SU SITIO** | Contexto que hace inteligible el lead, arriba; antecedentes compactos y fechados, en el tercio medio; implicaciones desarrolladas en el tercio final | Calidad |
| 09 | **RITMO GOBERNADO** | Longitud de frases variable; frases y párrafos cortos en los pasajes más complejos; sin muros de texto sin intertítulos ni respiros | Calidad |
| 10 | **CONCRECIÓN DOMINANTE** | Escenas, personas con nombre y acción, y cifras con denominador, fecha y comparación preceden a cada generalización | Calidad |
| 11 | **TENSIÓN HONESTA** | Toda pregunta que el texto abre se cierra dentro de la pieza o se declara no resuelta; el titular no pregunta lo que el texto no responde | Calidad |
| 12 | **CIERRE CON FUNCIÓN** | El último párrafo cumple al menos una: eco transformado de la apertura, implicación, siguiente hito verificable o imagen/detalle condensador. Cita por reflejo o resumen del lead = NO PASA | Calidad |
| 13 | **ATRIBUCIÓN COMPLETA** *(eliminatorio)* | Toda afirmación no presenciada tiene fuente identificable en el texto; fuente con nombre preferida; anónima aproximada («fuentes judiciales»), nunca genérica; lo contencioso se atribuye en los 2 primeros párrafos | BLOQUEANTE |
| 14 | **VERIFICACIÓN Y EXACTITUD** *(eliminatorio)* | Datos clave contrastados (≥2 fuentes o documento primario); citas literales no alteradas; alegaciones presentadas como alegaciones, con derecho de respuesta de los aludidos | BLOQUEANTE |
| 15 | **HECHO Y OPINIÓN SEPARADOS** *(eliminatorio)* | Ningún juicio valorativo del narrador se presenta como hecho en pieza informativa; el género va señalizado (noticia / análisis / opinión / crónica) | BLOQUEANTE |
| 16 | **LIMPIEZA DE OFICIO** | Sin redundancias ni muletillas de atribución, sin párrafo que repita el titular, sin datos huérfanos de contexto, sin errores lingüísticos | Calidad |
| 17 | **SIGLAS Y TÉRMINOS EXPLICADOS — EL LECTOR NO SABE NADA** | Toda sigla (CISA, KEV, CVE…) y todo término técnico o institucional se explica en su primera aparición — en el titular si ahí aparece, o en la primera frase del cuerpo — con su despliegue o una glosa breve de qué es y qué hace; ninguna sigla se usa como si fuera el hecho. Se comprueba listando cada sigla del titular y del cuerpo y localizando su explicación en el texto. **Excepción (Sergio, 2026-11-28): las siglas muy populares no se explican** — las que el lector común despliega sin pensar por su reconocimiento masivo (los ejemplos de Sergio: FIFA, NBA, NFL, F1; la lista no es cerrada, manda la prueba de popularidad; ante la duda, se explica) | BLOQUEANTE |

**Dictamen del bloque:** *excelente* = 12/12 en los criterios 01–12, o 11/12 con el único fallo menor y localizado (nombrado en el dictamen), **y** 13–15 en PASA. Un solo NO PASA en 13–15 elimina la calificación de excelente aunque la prosa brille. **El criterio 17 es bloqueante: un solo NO PASA y la pieza no sale, sea cual sea el resto del dictamen.** Fallos reiterados en 16 degradan un grado el dictamen del bloque.

## Líneas de dictamen — formato literal obligatorio

El `dictamen.md` de cada kit contiene **una línea por criterio**, con este formato exacto, para que la certificación pueda leerlas mecánicamente:

- Titular: `TITULAR-NN NOMBRE: PASA` — una línea por criterio, NN de 01 a 13 y NOMBRE el del criterio en su tabla (01 FIDELIDAD … 13 TESTADO, NO FORMULADO).
- **La llave — línea de lectura en frío (obligatoria, una por titular juzgado):** `LECTURA EN FRÍO DEL TITULAR: PASA (paráfrasis: <la paráfrasis que el juez escribió leyendo SOLO el titular>)`. Sin esta línea no hay certificación (comprobación n.º 13 de `verificar_kit.py`).
- Foto: `FOTO-NN NOMBRE: PASA` — una línea por criterio, NN de 01 a 12 y NOMBRE el del criterio en su tabla (01 HECHO REAL … 12 TÉCNICA Y CRÉDITO), más la línea de bloque `FOTO DICTAMEN: NARRA` y, cuando se alcanza el tope de búsqueda, la línea `FOTO PLAN B` o `FOTO PLAN C` con los criterios de calidad que quedan por debajo del estándar.
- Texto: `TEXTO-NN NOMBRE: PASA` — una línea por criterio, NN de 01 a 17 y NOMBRE el del criterio en su tabla (01 PROMESA EN 10 SEGUNDOS … 17 SIGLAS Y TÉRMINOS EXPLICADOS).

El veredicto de cada línea es `PASA`, `NO PASA` o `NO APLICA (justificación de género: …)`. Junto a cada línea, la evidencia citada que exige `arbitro_universal` (el pasaje, el dato o el test que lo sostiene). Una línea ausente = criterio no juzgado = certificación bloqueada.

## LA LLAVE — LECTURA EN FRÍO DEL TITULAR (orden de Sergio, 2026-11-28, «pon una llave: el titular en sí tiene que tener sentido solo»)

El titular viaja solo (se comparte sin clic, se lee en el feed sin la pieza), así que se juzga solo. Mecanismo, sin excepción:

1. **En producción:** antes de armar el resumen de arbitraje, el productor lee el titular elegido en voz alta, sin mirar el texto, y escribe su paráfrasis de lector frío en el registro del test (TITULAR-13). Si la paráfrasis necesita una sola palabra del artículo para completarse, el titular se reescribe ahí, no se traslada.
2. **En arbitraje:** el paquete presenta el titular **solo, primero y separado** de la pieza. El árbitro dicta su paráfrasis en frío y el veredicto de TITULAR-04 **antes** de leer el texto; ese orden queda asentado en el dictamen. Un árbitro que ya leyó la pieza no puede juzgar la lectura en frío de esa pieza.
3. **En certificación:** la comprobación n.º 13 de `verificar_kit.py` exige la línea `LECTURA EN FRÍO DEL TITULAR: PASA (paráfrasis: …)` por cada titular juzgado (la original y el del perfil). Sin línea, no hay KIT APROBADO.
4. **Fallas típicas que la llave caza:** fechas sueltas sin mes ni hecho («cuenta hasta el 30»), siglas que el lector común no despliega usadas como si fueran el hecho, cuentas atrás o plazos que solo existen dentro del texto, y metáforas de redacción («la llave», «el examen») que fuera de la pieza no significan nada.

**Precedente (2026-11-28):** «CISA cuenta hasta el 30: cinco fallas ya abren GeoServer sin contraseña» pasó producción y arbitraje con 41/41 porque el juez lo leyó con el artículo delante — para él «el 30» era el 30 de noviembre. Sergio, lector frío, lo cazó en segundos: «¿cuenta hasta el treinta de qué? Nadie entiende eso». De ahí esta llave: TITULAR-04 sube a BLOQUEANTE y su juicio se separa físicamente del texto.

## EL LECTOR NO SABE NADA — NO ASUMIR CONOCIMIENTO (orden de Sergio, 2026-11-28, «tú no debes asumir ni que yo ni que un lector sabe»)

Norma general de la casa, para cualquier tema: **se escribe asumiendo que el lector no sabe nada del tema** — ni quién es cada sigla, ni qué hace cada institución, ni qué significa cada término técnico. Nada se da por sabido: ni por el lector, ni por Sergio al revisar.

1. **Toda sigla se despliega o se glosa en su primera aparición.** Si la sigla está en el titular, su sentido tiene que ser comprensible desde el titular mismo (la llave, TITULAR-04); si entra en el cuerpo, la primera frase que la usa dice qué es — despliegue completo o glosa breve de función («CISA, la agencia de ciberseguridad de EE. UU.», «GeoServer, el programa con el que los gobiernos publican sus mapas en internet»).
2. **Todo término técnico o institucional** (un catálogo, un protocolo, una figura legal, una métrica) **se explica en lenguaje común la primera vez**, en una cláusula breve, sin convertir la pieza en un manual.
3. **Comprobación:** el productor lista cada sigla y término del titular y del cuerpo y localiza su explicación en el texto; el árbitro repite la lista contra la pieza. Una sigla sin explicación = **TEXTO-17 NO PASA = la pieza no sale**.
4. **Excepción — las siglas muy populares (Sergio, 2026-11-28):** no se explican las siglas que el lector común despliega sin pensar, por reconocimiento masivo y general. Los ejemplos que dio Sergio — **FIFA, NBA, NFL, F1** — son casos de referencia, **no una lista cerrada**: la regla es la prueba de popularidad (¿la conoce prácticamente todo el mundo sin contexto?), no el nombre concreto. Una sigla de nicho, técnica o institucional jamás entra en la excepción por parecerse a una popular; ante la duda entre popular y no popular, se explica — la explicación breve nunca daña, la sigla suelta sí.
5. **No es un añadido de estilo:** es la misma falla que la llave caza en el titular, extendida a todo el texto (precedente: la pieza de CISA jamás decía qué es CISA).

## Composición con la doctrina vigente — quién manda en caso de solape

Sin duplicar ni contradecir lo ya vigente; cada instrumento manda en lo suyo:

- **Esta skill fija el QUÉ se juzga:** los 42 criterios, sus niveles y sus líneas de dictamen. Es la rúbrica.
- **El Prompt Maestro de titular fija el CÓMO se produce el titular** (motores, reescritura por idioma, doble revisión CLIC/REENVÍO): sus reglas P11 — nombre conocido abre el titular y titular-chisme — viven aquí como los criterios TITULAR-06 y TITULAR-09, y su cumplimiento mecánico lo exige la **comprobación n.º 12** de `verificar_kit.py` (líneas «NOMBRE CONOCIDO ABRE EL TITULAR: PASA» y «TITULAR-CHISME: PASA» en el dictamen), que convive con las líneas TITULAR-06/09 sin sustituirlas.
- **El Prompt Maestro foto v6, §9, fija el CÓMO se produce la foto** (la foto narra la noticia, Paso 0 como ancla, encuadre profesional): la checklist de foto de esta skill lo **operativiza** en 12 comprobaciones binarias; donde §9 pide juicio, aquí hay criterio con nombre y línea.
- **`arbitro_universal` fija QUIÉN juzga y el procedimiento:** independencia del juez, capa determinista primero, cobertura por riesgo nuevo — **una auditoría externa por noticia: la pieza original completa (con estas tres checklists) + el texto del perfil si es un texto distinto, solo su texto; la foto se juzga una sola vez por noticia; las traducciones las verifica Jarvis** con registro por variante —, bucle de corrección y **tope de 3 rondas**. Esta skill no crea rondas ni jueces propios.
- **El criterio de contexto sobre menores** (decisión de Sergio, 2026-11-29) no es un añadido: vive en el criterio FOTO-04 y manda como bloqueante.

## Alcance y cierre

- **Alcance:** toda pieza de revista que produce Jarvis — **The Buyer's Pulse** desde ya; **Auto Buyer's Pulse** la adopta por su estándar propio cuando su frente lo incorpore. Fuera de alcance: software, documentos y mensajes (rigen sus propias rúbricas bajo `arbitro_universal`).
- **Regla de aplicación y cierre:** el cierre de cada producción **declara esta skill aplicada, con su evidencia**: las tres checklists con su veredicto por criterio (las líneas de dictamen del kit) y el dictamen por bloques (titular / foto Narra-Acompaña-Rellena / texto). Un cierre que no trae esa declaración no da la producción por terminada.
