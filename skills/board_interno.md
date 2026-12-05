---
name: board_interno
description: Board interno — revisión y auditoría en dos carriles (rápido: una capa, 3 jueces · completo: triple destilación 6·3·2), con diagnóstico separado del veredicto como regla permanente, paquete permanente por tema con deduplicación inline, relojes con falla de efectividad, Observador por scripts, Director que integra sin deliberar y compuertas mecánicas G0–G5. Usar cuando Sergio pida «board interno» o un encargo crítico necesite control independiente. NO usar para preguntas simples ni tareas de un paso (ruta directa del enrutador).
---

# Board interno — dos carriles, un solo sistema

*Arquitectura adoptada el 2026-12-04 (tema «velocidad del Board Interno»): mini board 3/3 + doble PASS de los jueces ejecutores externos — Gemini PASS 29/29 · Perplexity PASS CON ARREGLOS MENORES 27/29. Texto operativo canónico: Parte B de `~/workspace/board-interno/miniboard-velocidad-2026-12-04/lista-unica.md`. Esta skill la incorpora; en conflicto entre esta skill y la Parte B, manda la Parte B hasta que la skill se actualice.*

**ENMIENDA — CAPA DE ARBITRAJE SIN JUECES EXTERNOS (orden de Sergio, 2026-12-04 12:22 PT):** en el flujo real — no solo en el diagrama — la capa de arbitraje (Capa 4 del flujo estándar) la ejecuta el Board Interno con sus propios jueces internos. NO se despacha a Gemini, Perplexity ni ChatGPT como jueces de esa capa: Sergio lo ordenó por velocidad («si juzga Gemini y Perplexity eso va a demorar un montón… Solamente el board interno nada más») y ordenó expresamente que el cambio rija en el flujo real, no solo en el dibujo. Toda etiqueta, manifiesto o texto que nombre a esas IAs externas como jueces de la capa de arbitraje queda superado por esta enmienda.

El board juzga; no produce. Cada corrida corre en uno de dos carriles del mismo sistema — mismo paquete, mismas compuertas, misma plantilla, mismo registro de telemetría — y ninguna corrida despacha agentes fuera de la escala declarada en su acta de apertura. Sin manifiesto válido no hay corrida.

## Reglas rectoras (R1–R9)

- **R1.** Toda fase tiene reloj declarado antes de abrir; el tiempo total de la corrida es criterio de aceptación. Exceder el tope duro se asienta como **FALLA DE EFECTIVIDAD** en la métrica de la corrida.
- **R2.** Todo veredicto es binario por criterio (PASA / NO PASA) y cita su evidencia (archivo, salida o cifra, con fecha-hora) en la misma línea. Sin cita no hay veredicto.
- **R3.** Una corrida correcta que llega tarde cuenta como falla. Calidad y tiempo constan en todo acta.
- **R4.** Lo que un script del catálogo (§ Scripts) puede hacer, no lo hace ningún agente. Cada rol declara su parte script y su parte agente; una tarea mecánica ejecutada por un agente fuera del catálogo se asienta como desviación con causa.
- **R5.** Un script por tarea, con entrada, salida y registro propios. Ningún script nuevo absorbe la tarea de otro: se crea otro script.
- **R6.** El Observador vigila todos los relojes y el presupuesto de despachos durante la corrida y dispara la cura conocida en el momento del atasco, no al cierre.
- **R7.** El Director abre, clasifica, reparte, hace pasar las compuertas y es el único que integra la destilación final. No delibera, no vota, no destila contenido.
- **R8.** Cada Ejecutor produce solo su pieza (dictamen, destilación, verificación), contra su spec y su reloj; salirse de la pieza la invalida, no se «aprovecha».
- **R9.** Ningún rol nuevo entra sin justificar que reduce tiempo, sube precisión o ahorra tokens contra R1–R4. La justificación queda en el acta de la corrida que lo estrena.

## Régimen único de rondas (B1, 2026-12-04 — SEDE)

**Esta skill es la sede del régimen único de rondas de todo el sistema de boards; los demás textos lo adoptan por remisión a esta sección.** Toda deliberación entre pares — cruces entre asientos, consultas juez↔director y deliberaciones de board y mini board — corre con **máximo 3 rondas**; al cerrar la tercera sin acuerdo, el desacuerdo se asienta como disenso expreso y el caso **escala** (al mini board o, desde él, a la dirección) en vez de seguir deliberando. Queda derogada toda formulación anterior («2 firmes», «sin tope», «parada en la 3ª» como régimen aparte) dondequiera que aparezca. El bucle constructor/árbitro del gauntlet no es deliberación entre pares: corre hasta superar el listón y no consume estas rondas.

**Aplicación dentro de la arquitectura:** el tope de **2 rondas de cruce por punto** (§ Fases y relojes), más la **vuelta completa** por desacuerdo de fondo (regla de desacuerdo, § Fases y relojes), se mantiene dentro de este máximo de 3: agotadas las 2 rondas, el punto no sigue en cruce — sale por la regla de desacuerdo (de punto → disenso registrado que sube; de fondo → vuelta completa en la misma corrida) y, si tras la vuelta el desacuerdo persiste o la corrida cierra su 3ª ronda sin acuerdo, el disenso queda asentado y el caso escala según este régimen, sin una cuarta ronda. *(Línea incorporada a la Parte B §5 por el arreglo menor C-L5 del juez Perplexity, 2026-12-04.)*

## Carriles, clasificación y escala

**Carril RÁPIDO** (una capa, 3 jueces) — solo si se cumplen TODAS: tema repetido con veredicto completo previo vigente · delta que no toca criterios de aceptación · reversible sin costo material · no cierra el tema · paquete permanente al día.

**Carril COMPLETO** (6·3·2 íntegro) — si cumple CUALQUIERA de la lista cerrada: {cierre de tema · dinero/fondos · irreversibilidad · credenciales o exposición legal · crea/modifica regla permanente · toca una línea roja · primer veredicto sin precedente deliberado · sin §V resuelto cuando aplique · paquete permanente desactualizado}; ante duda o desacuerdo de clasificación → completo; y siempre en la 4ª corrida rápida de un tema (consolidación). Clasifica el Director, antes de abrir, asentado en el acta con el ítem aplicado.

**El carril rápido no cierra temas** ni deroga veredictos del completo.

**Escalada automática rápido → completo** por los 6 disparadores, sin nueva autorización, con lo dictaminado como insumo: (1) surge supuesto de la lista cerrada · (2) cualquier asiento vota NO ENTRA · (3) disenso sobre línea roja · (4) hecho nuevo fuera del paquete que afecte a un criterio · (5) asiento vacante tras agotar reemplazos · (6) diagnóstico insuficiente en >⅓ de los criterios.

**Control del rápido (anti-deriva):** la 4ª corrida rápida de un tema sube al completo para consolidación, con relectura de premisas compartidas en su pre-vuelo (si no llega a 4 en 30 días, la relectura se hace en el pre-vuelo de la siguiente rápida tras cumplir 30 días); muestreo a posteriori 1 de cada 5 corridas rápidas (y la primera de cada tema), en paralelo, sin bloquear — un criterio mal juzgado detectado expulsa el tema del rápido. Los conteos los lleva S-8/S-9, no un agente.

**Escala de agentes (declarada en el acta de apertura):** delta vacío o verificación de vigencia = **0–1** (solo scripts + Director, sin jueces) · carril rápido = **2–4 ejecutores** (3 jueces + Destilador) · carril completo = **10+** (11 jueces en 6·3·2 + Destilador).

**Presupuestos declarados por corrida:** tiempo (§ Fases y relojes) y **despachos de agente**: rápido ≤ **6** (Director, 3 jueces, Destilador, 1 margen de reemplazo) · completo ≤ **15** (Director, 11 jueces, Destilador, 2 márgenes). S-8 vigila el consumo de despachos **como un reloj más**: al agotarse sin veredicto, la corrida se asienta como falla de efectividad y escala, no sigue despachando. **Costo monetario: $0** en ambos carriles (agentes Muse internos y scripts locales); ante 429/límite entra la escalera de reemplazo en la misma ronda — reemplazar al 100 % o excluir y cerrar sin ese asiento.

## Las tres destilaciones (carril completo)

1. **D1 · 6 agentes → el encargo.** Cada uno dictamina: ¿completo?, ¿qué falta?, ¿qué sobra?, ¿qué riesgo?, ¿vara medible? Destilado: **encargo auditado** + acta. Veredicto: `ENCARGO_AUDITADO` | `ENCARGO_DEVUELTO` — si se devuelve, la corrida se detiene y el script bloquea la emisión.
2. **D2 · 3 agentes → la respuesta.** Distintos del productor. Veredicto **binario por criterio** (CUMPLE/NO_CUMPLE) con evidencia citada; el de la destilación: `CUMPLE` | `CUMPLE_CON_CAMBIOS` | `NO_CUMPLE`. Destilado: **dictamen** + acta.
3. **D3 · 2 agentes → la revisión.** Auditan si D2 midió contra el encargo auditado, si la evidencia sostiene cada veredicto y si algo de D1 se escapó. Destilado: **meta-dictamen** + acta, y **emisión del resultado**: APROBADO · APROBADO CON CAMBIOS · RECHAZADO (+ lista única de cambios si aplica). Con D2 en NO_CUMPLE, un APROBADO exige la justificación expresa de D3 registrada en el manifiesto (`justificacion_capa3`); sin ella el script no emite.

En el carril rápido corre una sola capa de 3 jueces con el mismo formato de dictamen; la destilación y la verificación de fidelidad siguen el pipeline de § Plantilla y destilación.

## Regla de pase por ámbito (B2 — precedencia escrita)

El pase se rige **por ámbito**, y cada ámbito remite al otro:

- **En corridas del Board Interno (este ámbito):** la Destilación 3 puede emitir APROBADO sobre un NO_CUMPLE de la Destilación 2 **solo** con la justificación expresa registrada en el manifiesto (`justificacion_capa3`); sin ella, el script no emite. Es la regla implementada y probada en `board_interno.py`.
- **En publicación:** manda el AND bloqueante del `arbitro_universal` — si un criterio bloqueante falla, la pieza no sale, sin excepción por justificación. Su texto rector vive en la skill `arbitro_universal`, sección «Reglas de Sergio» y «Arquitectura de independencia».

Ninguna de las dos reglas invade el ámbito de la otra: la justificación de D3 no habilita una publicación rechazada por el árbitro, y el AND del árbitro no anula una emisión del board con justificación registrada.

## Fronteras entre los tres árbitros (B11 — SEDE ÚNICA de este texto, L-11 del Board Interno, 2026-12-04: esta es la copia que manda; las demás skills citan con puntero a esta sede)

Tres figuras de arbitraje, tres objetos distintos; cada caso entra por el objeto que toca:

- **Pieza o encargo → Árbitro Universal** (`arbitro_universal`): audita piezas y encargos terminados antes de que salgan; si no pasa, no sale.
- **Proceso en marcha → Árbitro de Proceso** (`arbitro_de_proceso`): vigila que los procesos de muchos pasos no se detengan; redespacha, reasigna o aplica la ruta alterna.
- **Sistema completo → Board Interno** (`board_interno`): audita sistemas enteros por triple destilación y emite el resultado firmado.

**Precedencia por objeto mayor:** cuando un caso toca dos objetos, manda el árbitro del objeto mayor — **sistema > proceso > pieza** — y los demás actúan dentro de su capa, sin invadir la del que manda.

## Roles: qué es SCRIPT, qué es AGENTE y por qué

| Rol | Parte SCRIPT (sin tokens) | Parte AGENTE (juicio) |
|---|---|---|
| **Director** (1 agente) | S-1 le entrega el checklist de clasificación ya cotejado; S-6 le entrega el estado de cada compuerta; S-8 le entrega la declaración predictiva. | Clasifica ante duda (→ completo), abre o no abre en G0, reparte los despachos, decide la cura ante un atasco no tipificado, **integra la destilación final** (ensambla la lista única verificada en el producto y firma el acta). **NO hace:** votar criterios, redactar dictámenes, destilar contenido, verificar la fidelidad de lo que integra, tocar el paquete (lo actualiza el Destilador). |
| **Observador** (rol permanente; **no es un agente en espera**) | **S-4** (timers y latido) y **S-8** (telemetría histórica, predicción, vigilancia del presupuesto de despachos) ejecutan el rol por completo en lo mecánico. | Ninguna en operación normal. Solo si un atasco no tiene cura tipificada en la biblioteca de curas, el Observador-script lo eleva al Director, que decide. La vigilancia es comparación de marcas de tiempo y existencia de archivos: juicio cero (convertirla en agente permanente violaría R4). El rol existe desde la apertura de cada corrida. |
| **Jueces Ejecutores** (3 rápido / 6+3+2 completo; en paralelo, a ciegas entre sí) | Reciben el paquete ya deduplicado (S-2), el diagnóstico ya validado (S-3) y la plantilla ya armada (S-7): no gastan su ventana en preparar material. | Cada uno emite dictamen autónomo en formato fijo: veredicto binario por criterio con evidencia citada, condiciones numeradas, marcas propias de desacuerdo (insumo de S-5) y, si aplica, impugnación diagnóstica por cifra o voto «diagnóstico insuficiente» por punto. **NO hacen:** diagnosticar, leer dictámenes ajenos antes de sellar el suyo, negociar consenso, leer el expediente crudo completo. |
| **Destilador Ejecutor** (1 agente, serial) | S-5 le entrega la tabla y el delta ya extraídos; S-7 le entrega el armado de formato y el chequeo mecánico de la vara; S-9 ejecuta el versionado y archivo del paquete. | Destilación **semántica**: redacta la lista única sobre la tabla (razón por criterio en ≤2 líneas con su evidencia), traslada los disensos íntegros sin suavizarlos, formula las condiciones accionables y **consolida el paquete permanente** al cierre. **NO hace:** votar, extraer el delta a mano (S-5 o no hay G2), verificarse a sí mismo, cerrar el acta. |
| **Verificador Ejecutor** (juez rotativo; ya es uno de los jueces de la corrida — no es un despacho extra) | S-7 le entrega el chequeo mecánico de la vara ya marcado. | Coteja la lista única contra la tabla de S-5 con la vara de pulido en binario por ítem y firma PASA / NO PASA de fidelidad. Rota por corrida; nunca es el Destilador ni el Director. |
| **Reemplazantes Ejecutores** (pool declarado en el manifiesto: R1 y R2 por asiento y fase; solo existen si se disparan) | S-4 dispara el aviso y registra el reemplazo; reciben el paquete entero ya armado, sin preparación propia. | Dictaminan el asiento vacante dentro del remanente + margen único, a ciegas igual que el titular. **NO son** un voto extra: firman como el asiento sustituido, con la sustitución asentada. |
| **Roles evaluados y NO creados como agente (R9)** | **Verificador de Compuerta** = script S-6 bajo responsabilidad del Director. **Archivista del Paquete** = script S-9 bajo responsabilidad del Destilador. | Ambos trabajos son cotejo y movimiento de archivos: como agentes gastarían tokens sin subir precisión. |

**Control de la corrida (implementación vigente):** el Observador se implementa con `observador.py` (vigila movimiento, no contenido; destilación vencida, latido vencido o manifiesto sin marcas ⇒ orden de empuje y salida 3; cada pasada se anota en su registro; nunca marca nada como terminado; el job periódico cada 5 min está especificado en `~/workspace/board-interno/RELOJ.md` y su alta la hace la dirección — mientras no esté de alta, no se afirma que corre solo) y el Director con `director.py` (en cada transición valida el manifiesto, declara el **siguiente paso obligatorio** y consume las órdenes del Observador). S-4 y S-8 son las funciones de esos scripts dentro del catálogo; donde el catálogo exija una función que el script vigente aún no implementa, la corrida lo asienta como desviación con causa, nunca lo sustituye por trabajo manual de un agente en silencio.

## Scripts por tarea (catálogo cerrado S-1…S-9)

Cada script: una tarea, su entrada, su salida, su registro. Si un script no corre, su compuerta no pasa; ningún agente lo sustituye en silencio (R4).

| Script | Tarea única | Entrada | Salida | Registro |
|---|---|---|---|---|
| **S-1 Clasificador-checklist** | Cotejar el tema contra la lista cerrada de clasificación | Manifiesto borrador + paquete permanente | Ítem por ítem: cumple / no cumple / dudoso (lo dudoso lo decide el Director → completo) | Fila de clasificación en el acta de apertura |
| **S-2 Deduplicador de paquete** (SimpliVity inline) | Deduplicar toda la ingesta contra el paquete permanente, en G0 | Diagnóstico, precedentes citados, hechos nuevos declarados | Delta neto (solo lo nuevo o cambiado) + lista de lo deduplicado como cita vigente | Salida de deduplicación anexa al acta de G0 |
| **S-3 Validador de diagnóstico y foto fija** | Verificar campos, vigencia y hash/versión del objeto | Diagnóstico recibido + objeto juzgado | Diagnóstico juzgable / devolución con el campo o la vigencia que falta; foto fija fijada | Fila de validación por cifra en el expediente |
| **S-4 Timers y latido** (Observador) | Vigilar ventanas, latido al 50 % y vencimientos; disparar avisos | Relojes del manifiesto + rutas de avance de cada asiento | Avisos de no-avance y de vencimiento, con hora; reemplazos pre-despachados marcados | Log de timers de la corrida, anexo al acta |
| **S-5 Extractor de delta** | Extraer mecánicamente el delta de desacuerdo | Dictámenes sellados en formato fijo | Tabla criterio × asiento + delta-unión con origen por punto («por comparación» / «por marca») | Tabla y delta en el expediente, enlazados desde la lista única |
| **S-6 Verificador de compuertas** | Cotejar el criterio binario de G0–G5 | Salidas de S-2/S-3/S-5/S-7/S-8 y actas parciales | Por compuerta: PASA / NO PASA con el ítem que falta | Hoja de compuertas de la corrida |
| **S-7 Formato y derivación mecánica** | Armar plantillas, chequear la vara en su parte mecánica y derivar el veredicto global | Dictámenes, tabla S-5, lista única borrador | Plantilla armada; marcas de vara (cita ausente, disenso >3 líneas, renglón sin criterio); global derivado | Borrador marcado en el expediente |
| **S-8 Telemetría y predicción** (InfoSight) | Registrar la corrida, mantener la serie histórica, predecir atascos y vigilar el presupuesto de despachos | Logs de S-4, acta de cierre, registro histórico de todas las corridas | Fila de telemetría de la corrida; declaración predictiva de apertura; alertas de patrón | Registro histórico único del board (fuente de la revisión de la regla) |
| **S-9 Archivista de paquete** | Versionar, marcar superado y archivar el paquete permanente | Delta de cierre del Destilador + paquete vigente | Paquete en su nueva versión, con lo superado marcado y fecha de consolidación | Historial de versiones del paquete por tema |

## Fases, compuertas y relojes

Compuertas **G0–G5** — cada una con criterio binario y responsable, verificada mecánicamente por S-6; si una compuerta no pasa, la corrida se detiene ahí y reporta, no sigue gastando agentes aguas abajo:

| Compuerta | Cierra la fase | Criterio binario de paso | Responsable | Si no pasa |
|---|---|---|---|---|
| **G0 — Apertura** | Clasificación, paquete y diagnóstico | Manifiesto válido · carril clasificado contra la lista cerrada con ítem asentado · paquete deduplicado por S-2 con delta neto declarado (o «delta vacío» declarado) · diagnóstico completo en campos y vigente (S-3) · foto fija declarada · declaración predictiva de S-8 asentada · presupuesto de tiempo y de despachos declarado. Todo SÍ. | Director (juicio) sobre salida de S-2/S-3/S-6/S-8 | La corrida **no abre**: devolución al diagnosticador o al dueño del paquete con causa concreta. Costo incurrido: solo el pre-vuelo (3 min). Sin delta neto: se cita el veredicto vigente y se cierra aquí. |
| **G1 — Dictámenes sellados** | Deliberación de la capa/carril | Todos los asientos entregaron dictamen en formato fijo dentro de su ventana, o su vacante quedó resuelta por reemplazo o por escalada. | Observador (S-4, detección) → Director (cura) | Reemplazo según la regla de reemplazo; agotados los reemplazos en rápido → escalada automática al completo; en completo, la capa cierra con la vacante a la vista en el acta — jamás rellenada por Director, Observador o Destilador. |
| **G2 — Delta extraído** | Extracción mecánica | S-5 corrió sobre los dictámenes sellados y produjo la tabla criterio × asiento y el delta-unión con origen etiquetado por punto. | Destilador (responsable) sobre S-5 | La corrida se detiene: **prohibido** extraer el delta a mano. Se asienta falla de herramienta y se reporta. |
| **G3 — Cruce cerrado** | Cruce por delta | Todo punto del delta quedó cruzado, o asentado «no cruzado» con causa, o elevado como disenso registrado, o derivado a vuelta completa y resuelto tras ella o registrado. | Director | El punto no resuelto **no se extingue por reloj**: sube como disenso registrado (punto) o dispara vuelta completa (fondo). |
| **G4 — Destilación verificada** | Destilación y fidelidad | La lista única pasa la vara de pulido completa verificada por el **juez rotativo**, con el chequeo mecánico de formato de S-7 aprobado. | Juez rotativo verificador (juicio) sobre S-7 | Una vuelta al Destilador; al segundo fallo, la corrida se emite **NO DESTILADA** con el motivo a la vista y no pasa a G5 como producto pulido. |
| **G5 — Cierre y archivo** | Veredicto, acta y paquete | Veredicto global derivado mecánicamente · acta firmada por el Director con tiempos reales contra presupuesto y presupuesto de despachos consumido · paquete permanente actualizado por el Destilador (precondición) · fila de telemetría registrada por S-8 · línea §V asentada donde aplique. | Director | La corrida **no se da por cerrada**: el tema queda marcado «paquete desactualizado» si falta la actualización, y su próxima corrida no puede usar el carril rápido hasta regularizar. |

| Fase | Rápido | Completo | Forma |
|---|---|---|---|
| Pre-vuelo y G0 | 3 min | 3 min | Pipeline determinista (serial): sin G0 no hay despacho. |
| Dictámenes | 12 min | Capa 1: 18 min | **Fan-out/fan-in**: jueces en paralelo, contextos aislados y a ciegas; devuelven dictamen en formato fijo (condensado por diseño), nunca exploración cruda al Director. |
| Extracción + cruce | 2 + 5 min | Capa 1: 8 min · Capa 2: 4 min | Extracción por S-5 (mecánica); cruce solo sobre el delta, por criterio, en paralelo entre criterios independientes; **tope duro de rondas de cruce: 2 por punto**; lo no resuelto sale por la regla de desacuerdo. |
| Capas siguientes | — | Capa 2: 12 min · Capa 3: 10 min | **Pipeline determinista entre capas** (cada capa juzga la lista de la anterior) — el paralelismo vive **dentro** de cada capa, nunca entre capas. |
| Destilación, verificación y G4–G5 | 3 min | 3 min | Destilador redacta; Verificador rotativo verifica en pasada separada y solapada; Director integra y firma. |
| **Total** | **Presupuesto 25 min · Tope duro 30** | **Presupuesto 58 min · Tope duro 70** | Superar el tope = **falla de efectividad** asentada (R1/R3). El tope rápido absorbe un margen de reemplazo (+5); el completo, un margen de capa 1 (+8) con holgura. |

**Paralelismo y serialización (regla general):** en paralelo, todo lo que se descompone sin dependencia (jueces de una capa, criterios independientes en el cruce, preparación de plantilla por S-7 durante la deliberación). En serie, todo lo que tiene dependencia fuerte o un solo dueño: G0 → dictámenes → extracción → cruce → destilación → verificación → cierre; la unión de productos compartidos la hace un solo integrador, de a uno, con verificación tras cada unión.

**Reemplazo:** latido al 50 % verificado por S-4; sin avance, aviso y reemplazo pre-despachado; al 100 % sin entrega entra el reemplazo con **remanente + margen único** (+5 rápido / +8 capa 1 completo / +5 capas 2–3); R2 sin margen nuevo; agotados en rápido → escalada automática al completo. El silencio de un asiento nunca suma mayoría ni cuenta como asentimiento.

**Regla de desacuerdo (cruce por delta):** desacuerdo **de punto** → al agotar las rondas, sube como **disenso registrado** a la capa siguiente o a la lista única; desacuerdo **de fondo** (declarado por escrito por cualquier asiento, o persistente tras agotar el cruce sobre el expediente completo) → **vuelta completa automática en la misma corrida**, y solo tras ella, si persiste, disenso registrado con la vuelta asentada. Un acuerdo que evidencia posterior muestra erróneo se reabre en la corrida siguiente vía paquete permanente, sin reabrir el veredicto entero. Todo bajo el régimen único de rondas de esta skill (máx. 3, con escalada).

**Extracción del delta:** la hace S-5 por dos fuentes unidas — comparación mecánica por criterio (veredicto, condición y cifra) **y** marcas de desacuerdo de cada juez — con origen etiquetado por punto («por comparación» / «por marca»); todo punto del delta no cruzado queda asentado «no cruzado» con causa. El cruce corre **solo sobre el delta**: lo unánime consta y no se cruza; lo ya deliberado se cita por referencia exacta (regla de redeliberación), no se re-delibera. Entre capas fluye **solo la lista única de la capa anterior, con sus disensos registrados y el delta de la capa**; los dictámenes crudos quedan en el expediente, enlazados, y solo se abren si se dispara la vuelta completa o si un punto del delta cita expresamente un dictamen como su evidencia.

## Alimentación: diagnóstico, paquete permanente y delta

### Diagnóstico — separación diagnóstico/veredicto (REGLA PERMANENTE)

**La separación diagnóstico (fuera del board) / veredicto (dentro del board) es REGLA PERMANENTE del Board Interno, en ambos carriles** (respuesta expresa del mini board «velocidad del Board Interno», 3/3, 2026-12-04). El board jamás produce el diagnóstico ni mediciones sustitutas dentro de la deliberación; el diagnóstico llega hecho y validado por script antes de la apertura, y las tres capas del carril completo juzgan sobre el mismo diagnóstico recibido. Prohibido el censo manual dentro de la corrida.

- **Paquete mínimo cerrado, por cifra:** valor · script o fuente con identidad · fecha-hora de medición · salida cruda adjunta o enlazada · declaración de constructor y diagnosticador. Sin él, la corrida no abre (G0). Lo que llegue sin un campo entra etiquetado **«no medido»** y no sostiene por sí solo un PASA.
- **Vigencia:** medición anterior al último cambio del objeto = no medida para el criterio afectado.
- **Independencia (contrapeso inseparable):** si constructor = diagnosticador, se exige (a) salida cruda adjunta **y** (b) ≥1 medición por vía independiente del constructor, identificada. En rápido, el dato del constructor sin esa medición entra etiquetado «aportado por el constructor» y **no puede sostener por sí solo un PASA**; en completo, sin medición independiente el punto no abre.
- **Impugnación por cifra:** cualquier juez puede impugnar una cifra; suspende solo el criterio afectado; devolución a quien mide con 1 ronda de re-medición en rápido.
- **Excepciones tipificadas (acumulables, asentadas con causa):** **E-1 Inexistencia** (sin diagnóstico posible: se encarga como paso previo separado, con responsable y reloj propios, antes de abrir) · **E-2 No medibilidad** (el insumo del punto es la cita textual de la fuente, previa a deliberar, etiquetada «sin medición — juicio») · **E-3 No reproducibilidad en alto riesgo** (solo carril completo: la capa final ordena contra-medición a un frente distinto del constructor y del diagnosticador).
- Sin los contrapesos (insuficiencia por punto, impugnación con remedición, independencia verificada en el diagnóstico), la regla no rige: los tres asientos declararon que sin ellos su respuesta habría sido «solo práctica de este tema».

### Paquete permanente por tema

Estructura fija: spec vigente · historial de corridas con carril y veredicto · precedentes con fecha y spec contra la que se deliberaron · disensos previos sin resolver, visibles · delta de la corrida. Versionado con fecha de corte, **un solo escritor (el Destilador)** y **cierre = actualización en el acto** (nunca «después»); corrida que cierra sin actualizar deja el tema «paquete desactualizado» y su próxima corrida **no puede usar el carril rápido** hasta regularizar. La ingesta se deduplica **inline en G0** por S-2 (SimpliVity): lo vigente y ya deliberado entra como cita con referencia exacta y exhibible (documento, fecha, veredicto y línea de vigencia cuando la regla de redeliberación lo exige); lo que no se puede exhibir entra al delta como no deliberado.

**Delta:** el manifiesto declara el delta neto que entrega S-2. Sin delta declarable no hay corrida (se cita el veredicto vigente y se cierra en G0). «Delta vacío» declarado = verificación de vigencia (escala 0–1).

**Redeliberación (regla escalonada):** **(1) obligatoria** si el cambio toca un criterio de aceptación o una línea roja, **o** si un hecho del delta contradice la premisa del veredicto citado; **(2) revisión de vigencia declarada** si cambió la spec o el sistema sin tocar criterio, línea roja ni premisa: quien cita declara en una línea por qué el precedente sigue vigente (sin declaración, el punto entra al delta); **(3) cita directa** en todo lo demás.

**Foto fija:** versión/hash + fecha-hora PT del objeto juzgado, fijada por S-3 y declarada en la plantilla; el veredicto vale para esa foto. Si el objeto cambia durante la deliberación, el cambio posterior es delta de la próxima corrida.

**Paquete completo o no sale (compuerta de despacho):** cada destilación recibe el paquete según la sede única `contexto_completo_prompts` y pasa `~/workspace/contexto-completo-prompts/validar_paquete.py`; sin paquete válido, no hay despacho. Cada agente acusa recepción y declara huecos antes de dictaminar.

## Plantilla y destilación

**Plantilla única de salida** (nada fuera de ella: lo narrativo va al expediente; tamaño ≤1 página por cada 10 criterios):

```markdown
# Lista única — <tema> · <fecha> · Corrida <id>
## Carril: <rápido|completo> · Escala: <0–1 | 2–4 | 10+> · Clasificado por: Director contra ítem <nº> de la lista cerrada
## Foto fija juzgada: <versión/hash> · <fecha-hora PT>
## Tiempos reales: pre-vuelo <m> · dictámenes/capas <m> · extracción <m> · cruce <m> · destilación/verificación <m> · TOTAL <m> (presupuesto <25|58> · tope <30|70>) · Despachos: <n> (presupuesto <6|15>)
## Riesgos previstos (S-8): <declaración predictiva o «sin patrón»>
## Asientos: <n> entregaron · <n> sin entrega en ventana · reemplazos: <n, con causa>

## Veredicto global: <ENTRA | ENTRA CON CAMBIOS | NO ENTRA | ENCARGO_AUDITADO | NO_CIERRA>
(derivado mecánicamente por S-7 desde la tabla, según el tipo de corrida)

| # | Criterio | Veredicto | Evidencia citada | Votos |
|---|----------|-----------|------------------|-------|
| 1 | <criterio> | PASA / NO PASA | <fuente, fecha-hora> | <n/n · disenso de asiento> |

## Condiciones (numeradas, accionables, con responsable y verificación)
1. <condición> — <responsable> — <cómo se verifica>

## Disensos registrados (íntegros, ≤3 líneas cada uno)
- **<Asiento, criterio nº>:** <razón, sin editar su fondo>

## Delta deliberado en esta corrida / Citas a deliberación previa (referencia exacta)
- <documento, fecha, veredicto> — vigente / superado por <referencia> / redeliberado por la regla escalonada <peldaño>

## Métrica de la corrida
- Impugnaciones diagnósticas: <n> · Escaladas: <n, disparador> · Exceso sobre tope: <no | sí — FALLA DE EFECTIVIDAD> · Fidelidad: <PASA | NO DESTILADA, motivo>
§V: <cierre por apertura de Sergio: APLICA — pendiente | NO APLICA>
```

**Vocabulario del veredicto global (cerrado, derivado mecánicamente por S-7 desde la tabla):** propuestas/planes → **ENTRA** (todo PASA, sin condiciones) · **ENTRA CON CAMBIOS** (ningún criterio decisivo en NO PASA y hay condiciones numeradas) · **NO ENTRA** (algún criterio decisivo en NO PASA sin condición que lo subsane); auditorías de encargo → **ENCARGO_AUDITADO** (todo PASA) · **NO_CIERRA** con condiciones (algún NO PASA). Los veredictos internos de destilación conservan su vocabulario vigente: D1 `ENCARGO_AUDITADO | ENCARGO_DEVUELTO` · D2 `CUMPLE | CUMPLE_CON_CAMBIOS | NO_CUMPLE` (y binario por criterio CUMPLE/NO_CUMPLE) · D3/emisión `APROBADO · APROBADO CON CAMBIOS · RECHAZADO`.

**Vara de pulido (binaria, verificable punto por punto):** (a) un veredicto binario por criterio, sin terceros estados; (b) cada veredicto cita su evidencia (documento/script, fecha-hora) en la misma línea; (c) cada disenso íntegro en su razón, ≤3 líneas, sin adjetivos del destilador; (d) cero renglones sin criterio del manifiesto que los ampare; (e) cero texto de proceso y cero re-resumen de lo ya deliberado (se cita por referencia exacta); (f) veredicto global derivado mecánicamente de la tabla.

**Pipeline de destilación:** pasada 0 mecánica (S-5 extrae tabla y delta; S-7 arma la plantilla y marca el chequeo mecánico de la vara) → cruce sobre el delta → pasada semántica (el Destilador redacta sobre la tabla: veredicto binario por criterio, evidencia en la misma línea, disensos íntegros ≤3 líneas, cero relleno, cero relectura) → pasada de fidelidad separada (el Verificador rotativo coteja lista contra tabla con la vara de pulido: todo voto reflejado, ningún disenso alterado en sentido, ninguna afirmación sin cita, ninguna cifra fuera del diagnóstico; un «no» devuelve la pieza una sola vez; segundo fallo = emisión **NO DESTILADA** con el motivo a la vista). El Director integra la lista verificada y firma; no destila contenido ni se verifica a sí mismo.

## Telemetría, predicción y biblioteca de curas (InfoSight operativo)

**Registro (S-8):** por corrida — tiempos por fase contra presupuesto, despachos consumidos, reemplazos y causa, impugnaciones, escaladas y disparador, resultado de muestreo si aplica, exceso sobre tope. La serie es de **todas** las corridas del board, no solo de la en curso. El acta de apertura sin declaración predictiva de S-8 no pasa G0; el acta de cierre sin fila de telemetría completa no pasa G5.

**Biblioteca de curas conocidas** (se consulta antes de deliberar, vía declaración predictiva; ninguna cura se improvisa):

| Atasco tipificado | Señal (quién la detecta) | Cura pre-decidida |
|---|---|---|
| Asiento sin avance | Sin archivo de avance al 50 % (S-4) | Aviso + reemplazo pre-despachado; entra al 100 % según la regla de reemplazo |
| Paquete incompleto o sin delta | S-2/S-6 en G0 | No abre; devolución con causa; o cierre por cita si no hay delta |
| Diagnóstico insuficiente o vencido | S-3 en G0 / voto de juez por punto | Devolución a quien mide (1 ronda en rápido); el punto no se juzga sobre aire |
| Criterio ambiguo / diagnóstico impugnado en masa | Impugnaciones >⅓ de los criterios (S-8) | El problema es el diagnóstico: frente separado; si ocurre en 2 corridas seguidas del tema, revisión de la regla de diagnóstico, no del board |
| Desacuerdo de fondo | Declaración escrita de un asiento (cruce) | Vuelta completa automática |
| Premisa de precedente contradicha | Hecho del delta contra la cita (S-2/jueces) | Redeliberación del punto (regla escalonada, peldaño 1) |
| Tema que escala repetidamente en rápido | ≥2 escaladas en sus últimas 3 corridas rápidas (S-8) | Alerta previa: el tema se propone fuera del carril rápido en su próxima apertura |

**Revisión de la regla:** la arquitectura se revisa sobre el registro de S-8 (tiempos reales contra presupuesto, tasa de escaladas, tasa de reversiones en muestreo, impugnaciones por tema), en corrida de carril completo, cuando el registro muestre un patrón — no por impresión ni por una sola corrida.

## Reglas de toda corrida

- **Manifiesto primero:** `board_interno.py validar` → exit 0. Declara: encargo íntegro, criterios medibles, productor (no vota), asientos con ruta, vigilante, carril y escala, presupuestos de tiempo y despachos, destino del resultado. Las ventanas por fase viven en el manifiesto según § Fases y relojes (la implementación vigente de `board_interno.py` usa `ventanas_min` con defecto 60/45/30 min y latido 15 para las destilaciones — ver nota de implementación en el acta de adopción: alinear esos defectos con los relojes de la arquitectura es cambio de código pendiente de encargo, no de esta skill).
- **Registro con sustancia:** `registrar` exige producto y acta reales (mínimo verificable) y un acta que nombra a cada asiento con su posición; vacío o relleno no registra. Escritura del manifiesto atómica.
- **Evidencia o no vale:** todo veredicto cita su fuente; lo no verificado se declara «no verificado»; avances solo por medición contra pasos con evidencia.
- **Emisión persistida:** `emitir` escribe `resultado-final.md` junto al manifiesto; el chat es la entrega, no el asiento.
- Solo Sergio detiene una corrida, por orden expresa.

## Fase de ejecución: flujo y enjambre de boards

La ejecución de los cambios no espera al cierre total de la corrida: **cada resultado sellado por una destilación habilita en el acto la ejecución de sus ajustes**, sin aguardar a las destilaciones restantes. Esa ejecución corre como **enjambre de boards internos**: la lista se parte en grupos con dueño exclusivo; cada grupo lo ejecuta un agente y lo juzga su propio board (antes/después, con evidencia), y **un solo integrador sella grupo por grupo**.

Anti-colisión, sin excepciones:

- Ningún archivo pertenece a dos grupos activos; un solo escritor por archivo, y lo compartido lo toca solo el integrador.
- Registro de ejecuciones **idempotente**: repetir una unidad ya sellada es no-op, nunca una segunda aplicación.
- Lo irreversible no se paraleliza: va en serie, con respaldo previo y verificación antes de seguir.

## Flujo

1. Manifiesto → `validar` (exit 0) → S-1 clasifica el carril contra la lista cerrada (duda → completo) → activar el Observador (S-4/S-8; `--vigilar`, o pasada en cada transición; job periódico según `~/workspace/board-interno/RELOJ.md`).
2. G0: S-2 deduplica la ingesta y declara el delta neto; S-3 valida el diagnóstico y fija la foto; S-8 asienta la declaración predictiva; el Director abre o devuelve con causa.
3. Dictámenes a ciegas en paralelo (fan-out) → G1 → S-5 extrae tabla y delta → G2 → cruce solo sobre el delta → G3.
4. (Completo) D2 y D3 igual, capa por capa: entre capas fluye solo la lista única verificada; el Director declara cada paso y consume las órdenes.
5. Destilación (Destilador) → verificación de fidelidad (Verificador rotativo) → G4 → el Director integra y firma → S-9 actualiza el paquete permanente y S-8 registra la telemetría → G5.
6. `emitir` → resultado entregado a Sergio por iniciativa propia, con su lista única de cambios y el acta de la corrida junto al manifiesto.

## Cuándo NO corre

Preguntas simples, un dato, un paso: ruta directa. Si Sergio ordena ejecutar sin revisión en un caso concreto, su orden manda y la omisión se registra como orden suya.
