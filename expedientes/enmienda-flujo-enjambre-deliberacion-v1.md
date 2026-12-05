# Enmienda al flujo del Enjambre — Etapa opcional de deliberación multiagente

## Encabezado

- **Origen:** veredicto **ENTRA CON CAMBIOS** del Board Interno, corrida `deliberacion-en-flujo-2026-12-04` (carril completo, triple destilación 6·3·2; lista única en `~/workspace/board-interno/deliberacion-en-flujo-2026-12-04/lista-unica.md`).
- **Orden de ejecución:** Sergio, 2026-12-04 21:58 PT — «Okay, ejecútalo».
- **Fecha de esta enmienda:** 2026-12-04.
- **Objeto enmendado:** el flujo de la skill `enjambre_de_agentes` (agentes en paralelo, un solo integrador).
- **Estado:** vigente como norma desde su integración en la skill. **La etapa que crea NO es invocable todavía:** su invocación queda cerrada hasta que se cumpla la condición 1 (presupuesto de tokens por invocación medido y fijado por escrito). La única corrida permitida antes de ese cumplimiento es la propia prueba pre-registrada que produce la medición.
- **Qué es esta enmienda:** incorpora al Enjambre, como etapa opcional de juicio, la deliberación estructurada entre 5 instancias de un mismo modelo, con las 5 condiciones del veredicto incorporadas como reglas operativas (secciones 3 a 7). No crea un sistema aparte ni un segundo flujo en paralelo: es una etapa dentro del flujo vigente, subordinada a él y a la puerta única de `enrutamiento_hibrido`.

## 1. La etapa

### 1.1 Composición

- **Comité de 5 productores:** cinco instancias de **una misma familia de modelos** de la casa, que trabajan sobre el mismo encargo de juicio. No es un panel de modelos distintos: la diversidad de modelos sigue siendo propiedad del board de IAs distintas, que esta etapa no reemplaza.
- **Árbitro como etapa separada:** un asiento **distinto de los 5 productores**, que juzga **por reglas escritas** (los criterios declarados en el manifiesto de la invocación) y **puede rechazar las cinco propuestas**. El árbitro no produce propuesta propia ni vota entre pares: aplica la vara y emite veredicto con nivel de confianza, o declara incertidumbre si la compuerta de evidencia no se satisface.
- **Integrador:** el del Enjambre, como en toda corrida — un solo integrador une el producto de la etapa al conjunto y verifica tras la unión. La etapa no integra por su cuenta.

### 1.2 Protocolo de 7 etapas

Toda invocación corre, en este orden y sin saltarse ninguna:

1. **Análisis independiente.** Cada productor recibe el encargo completo (paquete válido según `contexto_completo_prompts`) y produce su propuesta **sin contacto con las demás**: ningún productor lee, cita ni conoce las propuestas ajenas en esta fase.
2. **Congelamiento.** Cada propuesta se cierra y se sella conforme al mecanismo de la sección 5. Sin los 5 sellos completos no se abre ninguna propuesta.
3. **Debate / crítica cruzada.** Con los sellos completos, las propuestas se abren simultáneamente y cada productor critica las de los demás contra los criterios declarados.
4. **Réplica.** Cada productor responde a las críticas recibidas sobre su propuesta. **Tope duro: UN ciclo de crítica + réplica por invocación.** No hay segundo ciclo: lo que no se resuelve en el ciclo único pasa al árbitro como desacuerdo asentado, no como nueva ronda.
5. **Verificación externa.** Las afirmaciones verificables de las propuestas se contrastan **con herramientas y fuentes externas al comité** (scripts deterministas, contraste contra la fuente primaria), nunca con voto de los agentes. El resultado de la verificación es insumo del árbitro, no una votación más.
6. **Arbitraje.** El árbitro juzga por reglas contra los criterios del manifiesto, con las propuestas, el ciclo de crítica y réplica, y la verificación externa sobre la mesa. Puede aprobar una propuesta, aprobarla con cambios, o **rechazar las cinco** y declarar la incertidumbre.
7. **Veredicto con nivel de confianza.** La salida de la etapa es un veredicto que declara: la propuesta adoptada (o el rechazo total), los criterios medidos uno por uno, el nivel de confianza, y los desacuerdos no resueltos asentados como tales. Ese veredicto vuelve al flujo del Enjambre como producto de una unidad, sujeto a la integración y verificación del conjunto como cualquier otro producto.

### 1.3 Fronteras de la etapa (reglas duras)

- **Nunca paso obligado.** La etapa se invoca solo cuando el juicio pertenece a una clase del catálogo cerrado (sección 2) y el manifiesto de la corrida la declara. El trabajo diario del Enjambre no la usa.
- **Prohibida en urgencias de minutos.** Cuando rige el protocolo primario de urgencia, la etapa no se invoca: serializa el juicio y su costo rompe ese protocolo (veredicto de la corrida, criterio C2).
- **La verificación no se delega a los agentes.** La verificación sigue siendo la del flujo: scripts deterministas y contraste contra la fuente. Ningún voto del comité sustituye una verificación.
- **Sin presupuesto declarado no hay invocación** (sección 3), y toda delegación externa de la etapa cruza la puerta única de `enrutamiento_hibrido` con su presupuesto de corrida, como cualquier delegación del Enjambre.
- **Costo $0 y ritmo anti-límite**, como en todo el Enjambre: rutas gratuitas verificadas; ante 429 se baja de peldaño, no se fuerza.

## 2. Condición 2 — Catálogo cerrado de clases invocables

La etapa solo puede invocarse para juicios de estas **3 clases, enumeradas y cerradas**:

1. **Validaciones de arquitectura** — juicios sobre el diseño de un sistema, flujo o infraestructura antes de construirlo o de prometerlo.
2. **Cambios de norma** — juicios que crean o modifican una regla permanente del sistema (skills, protocolos, reglas de la casa).
3. **Auditorías de sistema** — juicios sobre un sistema completo en marcha, no sobre una pieza ni sobre un proceso aislado (esos objetos tienen su árbitro propio, sección 6).

Reglas del catálogo:

- **Ninguna clase entra por analogía.** Que un juicio se parezca a una clase no lo hace invocable. Fuera de las 3 clases, la etapa no se abre.
- **Acto que crea una clase nueva:** un **nuevo veredicto del Board Interno** que la apruebe expresamente. Crear una clase es en sí mismo un cambio de norma (clase 2), así que pasa por el Board Interno en carril completo; ninguna decisión del Director, del integrador ni de un árbitro de la etapa puede crearla.
- **Verificación de la condición:** el catálogo queda cerrado y enumerado en este texto (§2) y replicado en la sección de enmienda de la skill `enjambre_de_agentes`.

## 3. Condición 1 — Presupuesto antes de operar (compuerta de invocación)

- **Ninguna invocación de la etapa corre hasta que exista un presupuesto de tokens por invocación declarado por escrito.** Hoy ese presupuesto **no existe**: la etapa nunca ha corrido y su costo por invocación no está medido. El rango de costo 2,1–3,4× citado en la investigación es antecedente de literatura sobre otros sistemas, **no** es presupuesto de esta etapa y no puede usarse como tal (disensos C3 de la corrida).
- **Quién fija el primer presupuesto:** la medición de la prueba pre-registrada de la sección 4, que corre bajo el tope ya declarado de **1 ciclo de crítica + réplica**. La prueba es la única corrida de la etapa autorizada antes de que exista presupuesto, y su objeto es producir esa medición.
- **Efecto de la medición:** el costo medido en la prueba se convierte en el **presupuesto permanente de toda invocación posterior**, y queda citado en esta enmienda (o en su versión sucesora) antes de la primera invocación real. Toda invocación declara su presupuesto contra esa cifra y reconcilia el costo real al cierre, como manda la puerta única.
- **Estado mientras tanto:** la etapa **existe en norma pero está cerrada a invocación**. Declararla operativa, o invocarla para un juicio real antes de la medición, viola esta enmienda.

## 4. Condición 3 — Vía única de prueba (reconciliación de la doble vía)

La corrida detectó una doble vía sin jerarquía: el experimento diseñado contra la frase «probar en el primer juicio real». Esta enmienda la reconcilia expresamente:

- **Vía rectora (única):** el **experimento diseñado A/B/C + grupo D** del diseño E5 de la investigación (`investigacion-deliberacion-multiagente`): deliberación completa contra grupos de control, con el **grupo D = self-consistency emparejado por presupuesto y por número de generaciones**, sobre un **banco de preguntas verificables**, con las **10 métricas** del diseño y los **criterios de adopción y descarte pre-registrados** antes de correrlo. La adopción de la etapa solo procede tras ejecutar ese experimento y aplicar su criterio de descarte.
- **Vía subordinada:** «probar en el primer juicio real» **no es una vía de adopción**. El primer uso real de la etapa solo procede **después** de la adopción por el experimento, ya con el presupuesto de la sección 3 fijado. Ningún juicio real puede usarse como sustituto del experimento ni como atajo de adopción.
- **Verificación de la condición:** esta sección es la declaración escrita de la vía única, previa a correr la prueba; el resultado del experimento se registra contra ella y contra sus criterios pre-registrados.

## 5. Condición 4 — Mecanismo de congelamiento

La independencia de los productores es un artefacto comprobable, no una afirmación. Mecanismo operativo, obligatorio en toda invocación (incluida la prueba):

1. **Archivo propio por productor.** Cada productor escribe su propuesta en un **archivo exclusivo** dentro del expediente de la corrida de la etapa (un archivo por productor, ningún archivo compartido en esta fase — la exclusividad es la del Enjambre).
2. **Sello al cerrar.** Al cerrar su propuesta, se registra en el **registro de congelamiento** del expediente: el **hash del contenido** del archivo y la **hora** del sello. Propuesta sin sello no existe para la etapa.
3. **No-contacto verificable.** Ningún productor accede a las propuestas de los demás **antes de que su propio sello exista**. La evidencia de no-contacto es el propio registro: los 5 sellos con sus horas, conservado en el expediente; si un acceso anterior al sello no puede descartarse con ese registro, la invocación se declara inválida y no produce veredicto.
4. **Orden fijo.** Propuestas → **sellos completos (5 de 5)** → apertura simultánea para la crítica → réplica (un ciclo, §1.2) → verificación externa → árbitro. Ninguna apertura parcial: con menos de 5 sellos no se abre ninguna propuesta.
5. **Árbitro separado y registrado.** El árbitro es un asiento distinto de los 5 productores; su juicio por reglas queda registrado como **artefacto separado** en el expediente (no dentro de ninguna propuesta ni del acta de un productor), de modo que sea verificable que juzgó como etapa separada.
6. **Verificación de la condición:** mecanismo descrito en esta sección; la evidencia de congelamiento (registro de sellos) se registra en la primera invocación y en todas las siguientes.

## 6. Condición 5 — Contraste contra las fronteras B11

La condición 5 exige contrastar esta enmienda contra el **texto literal B11** antes de la entrada en vigor. Sede única del texto: skill `board_interno`, sección «Fronteras entre los tres árbitros (B11 — SEDE ÚNICA…)». Texto literal:

> Tres figuras de arbitraje, tres objetos distintos; cada caso entra por el objeto que toca:
>
> - **Pieza o encargo → Árbitro Universal** (`arbitro_universal`): audita piezas y encargos terminados antes de que salgan; si no pasa, no sale.
> - **Proceso en marcha → Árbitro de Proceso** (`arbitro_de_proceso`): vigila que los procesos de muchos pasos no se detengan; redespacha, reasigna o aplica la ruta alterna.
> - **Sistema completo → Board Interno** (`board_interno`): audita sistemas enteros por triple destilación y emite el resultado firmado.
>
> **Precedencia por objeto mayor:** cuando un caso toca dos objetos, manda el árbitro del objeto mayor — **sistema > proceso > pieza** — y los demás actúan dentro de su capa, sin invadir la del que manda.

### Contraste por frontera

- **Frontera Árbitro Universal (objeto: pieza o encargo terminado, antes de que salga).** La etapa **no audita piezas ni encargos terminados** y no tiene potestad de bloquear ni de habilitar una salida: produce un juicio interno dentro de una corrida del Enjambre, y ese juicio es un producto más, sujeto a las compuertas que el encargo exija — incluida la del Árbitro Universal donde éste sea compuerta. **Conclusión: no sustituye al Árbitro Universal ni invade su objeto.**
- **Frontera Árbitro de Proceso (objeto: proceso en marcha que no debe detenerse).** La etapa no vigila procesos, no redespacha, no reasigna ni aplica rutas alternas. Una invocación de la etapa dentro de una tarea multipaso queda, como cualquier unidad, **bajo** la vigilancia del Árbitro de Proceso de esa tarea, que puede intervenir sobre ella si se detiene. **Conclusión: no sustituye al Árbitro de Proceso; opera dentro de su capa de vigilancia cuando la tarea la tiene.**
- **Frontera Board Interno (objeto: sistema completo; emite el resultado firmado).** La etapa no audita sistemas por triple destilación ni emite veredictos con efecto de norma: sus veredictos son juicios de corrida, internos al Enjambre. Los veredictos que crean o modifican norma — incluido crear una clase nueva del catálogo (§2) — **siguen siendo del Board Interno**, y esta misma enmienda nace de uno de sus veredictos. Cuando un caso toca dos objetos, manda la precedencia B11 (sistema > proceso > pieza) y la etapa actúa dentro de su capa, sin invadir la del que manda. **Conclusión: no sustituye al Board Interno ni le disputa su objeto.**

**Conclusión general del contraste:** la etapa es una **etapa de producción de juicio dentro del Enjambre**, sin potestad de veredicto permanente ni de auditoría de piezas. Las tres fronteras B11 quedan intactas. Cita del texto B11 y resultado del contraste registrados en esta sección, que forma parte del expediente de la enmienda.

## 7. Vigencia y relación con el resto del sistema

- Esta enmienda se integra a la skill `enjambre_de_agentes` como sección «Enmienda 2026-12-04 — Etapa opcional de deliberación», que resume las reglas operativas y apunta a este documento como texto completo.
- No contradice la puerta única (`enrutamiento_hibrido`): toda delegación externa de la etapa pasa por la puerta, con presupuesto declarado contra la matriz del gestor; la puerta declara y contrasta, no reserva ni descuenta cuota.
- Lo que sigue, en orden: (1) correr el experimento de la sección 4; (2) con su medición, fijar el presupuesto de la sección 3 en una versión sucesora de esta enmienda; (3) solo entonces, primera invocación real dentro del catálogo de la sección 2.
- Modificar esta enmienda es un cambio de norma (clase 2): pasa por el Board Interno.
