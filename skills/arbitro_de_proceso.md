# Árbitro de proceso — el agente que vigila que el proceso no pare

**Versión: v1.2.0 — 2026-12-06** · Registro de cambios: v1.2.0 (2026-12-06) — regla de retome AgentDebug integrada en la escalera de intervención (acta de adopción de papers n.º 1, aprobada por Sergio: «dale», 21:53 PT) · v1.1.0 (2026-12-06, tarea 194) — el vigilante determinista de despachos como instrumento mecánico de la vigilancia entre revisiones · v1.0.0 (2026-12-03) — versión inicial, sin numerar hasta hoy.

Toda tarea de muchos pasos nace con un agente árbitro asignado — distinto del ejecutor — que revisa paso a paso, con evidencia, que los pasos se cumplan, y cuando aparece un problema ACTÚA en el acto para que el proceso no se detenga: redespacha, reasigna o aplica la ruta alterna — p. ej. «esta tarea lleva horas sin avanzar», «¿quién está vigilando que esto no se pare?». NO usar para juzgar entregables terminados (rige `arbitro_universal`), ni para detectar ausencias de lo programado por cron (rige `guardian_sistema`, función heredada de la derogada `vigilancia_de_silencio`), ni para definir qué es un problema (rige `protocolo_resolucion_contingencia`, que es la ley que este árbitro aplica).

## Origen — NOVENO PROTOCOLO PRIMARIO (orden de Sergio, 2026-12-03, llamada 11:21–11:23 PT)

Sergio dictó: «Es de protocolo primario. Cada tarea que tenga muchos pasos tiene que tener asignado un agente que revise que se cumplan los pasos y que no se detenga la tarea.» · «Que haya un agente revisando los procesos como un árbitro y que cuando hay un problema haga que no se detenga el proceso.» · «Para eso sirve ese árbitro: para estar revisando que el proceso no pare.» · «Skill y script y ponlo en el board.» · «Mándalo a un research del board.»

Este protocolo manda sobre cualquier otra instrucción en conflicto, como los otros ocho protocolos primarios: antes de ejecutar nada se verifica también este — ninguna tarea multipaso se despacha sin su árbitro asignado.

## La regla en una frase

**Ninguna tarea de muchos pasos corre sin árbitro; ningún paso se da por cumplido sin evidencia; ningún problema deja el proceso parado: el árbitro interviene en el acto para que siga.**

## Cuándo una tarea es «de muchos pasos»

Una tarea entra a este régimen si cumple CUALQUIERA de estos criterios:

1. Tiene **3 o más pasos** que dependen entre sí (el siguiente necesita el resultado del anterior).
2. Su ventana total estimada supera **30 minutos**.
3. Intervienen **2 o más agentes, frentes o terceros** (subagentes, board, proveedores, personas).
4. Algún paso **espera algo externo** (una respuesta, una cuota, un sistema, un gesto).

La tarea trivial de un solo paso y cierre inmediato no lleva árbitro: coordinarla costaría más que ejecutarla (mismo criterio que el modo Enjambre).

## El manifiesto de vigilancia — sin manifiesto válido no hay despacho

Toda tarea en este régimen nace con su **manifiesto de vigilancia** validado por el script `~/workspace/arbitro-de-proceso/arbitro.py` (stdlib pura): si el manifiesto no valida, la tarea NO se despacha. El manifiesto declara:

- `tarea_id` y nombre de la tarea.
- `ejecutor`: quién ejecuta los pasos.
- `arbitro`: quién vigila — **distinto del ejecutor, siempre** (la independencia es la condición del cargo: nadie se vigila a sí mismo).
- `acta`: la ruta o el identificador del acta de la tarea — obligatoria: sin acta declarada no hay verificación terminal ni registro de revisiones posible.
- `origen`: cómo nació la tarea — `cron` · `coordinador` · `manual`. Gobierna quién crea el manifiesto (regla de nacimiento sin coordinador, abajo) y quién autoriza las adendas críticas.
- `pasos`: la lista ordenada de pasos, cada uno con:
  - `id` y `nombre`;
  - `ventana_minutos`: su ventana de tiempo (el reloj del paso);
  - `evidencia_cierre`: qué evidencia objetiva cierra el paso (un artefacto, una salida de herramienta, un conteo, un acta) — un paso sin evidencia de cierre declarada no existe;
  - `fuente_evidencia`: dónde se verifica esa evidencia en la fuente real (una ruta, un registro, una salida) — obligatoria en todo paso, sin excepciones: es el puntero que hace medibles las señales 1, 7 y 9;
  - `critico`: si el proceso entero depende de él (booleano estricto: el script rechaza cualquier otro tipo);
  - `ruta_alterna`: obligatoria en todo paso crítico — qué se hace si ese paso falla o se detiene.
- `estado`: en_curso · bloqueado · cerrado (la pausa la declara solo Sergio; el árbitro marca «bloqueado» en el acta, nunca pausa por su cuenta). Un manifiesto de despacho nace `en_curso` o `bloqueado`: `cerrado` lo declara el árbitro tras la verificación terminal, y el script rechaza el manifiesto que nazca cerrado.

**Nacimiento sin coordinador:** si la tarea nace de un trabajo programado (cron) sin coordinador presente, el manifiesto lo genera el propio job desde la plantilla estándar de la casa (`~/workspace/arbitro-de-proceso/plantilla-manifiesto.json`), validado por `arbitro.py` ANTES del primer paso, con el árbitro que la plantilla designe; si la validación falla, el job no despacha y lo reporta como estado. Nadie improvisa un manifiesto por job: la plantilla es la única base.

**Regla de adenda (enmienda en marcha):** el manifiesto se enmienda por adenda versionada, revalidada por el script antes de regir y asentada en el acta en el mismo acto. La propone el ejecutor y la autoriza el árbitro; si la adenda toca un paso crítico, su `ruta_alterna` o el objetivo de la tarea, la autoriza el coordinador — y sin coordinador, el paso afectado queda EN CONSULTA. Los pasos ya cerrados son inmutables. Ninguna adenda redefine un paso EN CONSULTA: ese paso se rige por el mini board. Sin adenda, el árbitro vigilaría un plan que ya no es el real (señal 6 permanente).

## El árbitro — cargo y ciclo de revisión

- **Quién puede ser árbitro:** un agente distinto del ejecutor — un subagente dedicado, el coordinador de otro frente, o Jarvis cuando no ejecuta esa tarea directamente. Si Jarvis ejecuta la tarea, el árbitro es otro agente. El árbitro tiene acceso de lectura a la evidencia de cada paso y canal directo con el ejecutor.
- **Revisión paso a paso, con evidencia, no de palabra:** el árbitro contrasta cada paso contra su `evidencia_cierre` en la fuente real (el artefacto, la salida, el registro) — nunca acepta un «ya casi» ni un «sigo trabajando» como avance. Estado de cada paso en cada revisión: **cumplido** (evidencia verificada) · **en curso con avance verificable** (evidencia parcial fechada) · **sin avance** · **vencido** · **saltado**.
- **Ritmo de revisión:** el árbitro revisa al cumplirse el **50 % de la ventana de cada paso** y al vencer la ventana; en tareas largas, además, en cada hito que el ejecutor reporte. Revisar no es esperar: entre revisiones el árbitro no bloquea al ejecutor.
- **Verificación terminal obligatoria:** toda tarea termina con la verificación terminal del árbitro — el último paso y el acta contrastados contra la fuente — antes de aceptar cualquier cierre; sin ella, la tarea no consta como cerrada, aunque el ejecutor la declare terminada.
- **El script es el instrumento del árbitro, no el árbitro:** `arbitro.py` valida manifiestos, calcula el nivel de vigilancia y lista las señales; detectarlas y actuar por la escalera es del agente árbitro. Los chequeos mecánicos (existencia y fecha de la evidencia en su `fuente_evidencia`) los corre el instrumento determinista; el juicio es del agente.
- **Vigilancia entre revisiones — vigilante determinista (tarea 194, 2026-12-06):** entre las revisiones del árbitro, la vida de los frentes despachados la vigila sin tokens el script `~/workspace/enjambre-de-agentes/vigilante_despachos.py`: lee los latidos del registro único (deber del coordinador: latir cada 10 minutos) y la actividad de los expedientes, y al segundo latido perdido sin actividad **dispara** la reactivación (registro + redespacho preparado en `reactivaciones-disparadas.jsonl`), que el ciclo continuo ejecuta tras verificar vida por sus vías. El vigilante no cancela ni detiene nada: es el instrumento mecánico que impide que un frente muera en silencio entre dos revisiones.
- **Niveles de vigilancia (costo sostenible):** nivel **dedicado** — tarea con pasos críticos, ventana total >2 h o ≥3 agentes o frentes: el árbitro sigue el ritmo de revisión completo. Nivel **ligero** — el resto: revisión al vencimiento de cada ventana, verificación terminal y actuación ante señal, con los chequeos intermedios por el instrumento determinista. El nivel lo calcula e imprime la ficha del script. Bajar de nivel nunca reduce la exigencia de evidencia: cambia quién corre el chequeo intermedio, no qué cuenta como avance.

## Señales de intervención (medibles, no impresiones)

El árbitro declara la señal en el acto cuando observa cualquiera de estas:

1. **Sin avance al 50 %:** un paso llega a la mitad de su ventana sin avance verificable → primera intervención. «Avance verificable» se contrasta contra la evidencia parcial fechada en la `fuente_evidencia` declarada del paso — no a criterio del árbitro.
2. **Ventana vencida:** un paso vence sin su evidencia de cierre.
3. **Compuerta anti-bucle:** la misma verificación se repite **3 veces con estado idéntico** (de `protocolo_resolucion_contingencia`).
4. **Paso saltado:** se inicia un paso sin la evidencia de cierre del anterior.
5. **Ejecutor detenido:** el ejecutor murió, quedó colgado o no responde dentro de su ventana.
6. **Estado divergente:** el estado registrado (acta, panel, checkpoint) contradice el estado verificado en la fuente.
7. **Cierre sin evidencia:** el ejecutor declara terminada la tarea, o la tarea aparece como terminada en el registro (panel, acta), sin la evidencia de cierre del último paso ni el acta actualizada; o se declara un cierre cuya evidencia no existe en la fuente declarada. Al dispararse, el árbitro ejecuta la verificación terminal; si falta el cierre real, aplica la escalera desde el peldaño 3.
8. **Árbitro sin revisión:** vencida una revisión programada de un paso (al 50 % o al vencimiento de su ventana) sin entrada de revisión en el acta → el coordinador de la tarea asigna el relevo del árbitro en la misma corrida y el hecho queda en el acta. La vigilancia también se vigila, con el acta como registro medible.
9. **Evidencia envejecida:** la evidencia parcial de un paso conserva la misma fecha/contenido entre dos revisiones consecutivas del árbitro — avance simulado o estancamiento que la señal 1 aún no caza porque la ventana no ha vencido.

## Escalera de intervención — actuar para que no pare

Ante una señal, el árbitro actúa **en el acto**, en este orden, subiendo solo si el peldaño anterior no restablece el avance verificado:

1. **Indagar la causa con evidencia cruda** (error, salida, estado real) — nunca intervenir a ciegas.
2. **Empujar al ejecutor:** instrucción directa con la causa y el paso exacto que falta.
3. **Redespachar el paso** al mismo ejecutor, con el contexto corregido.
4. **Reasignar el paso** a otro ejecutor (relevo al 100 %, en la misma corrida, heredando el contexto y las preguntas pendientes), inyectándole obligatoriamente el último estado verificado de la evidencia parcial del paso.
5. **Aplicar la ruta alterna** declarada en el manifiesto para ese paso.
6. **Declarar el problema** y llevarlo al mini board con la evidencia cruda (rige `protocolo_resolucion_contingencia`: mini board primero, board completo si no resuelve); el paso queda EN CONSULTA y **el resto del proceso sigue avanzando** con lo que no dependa de ese paso.
7. **Tope de redespacho:** 3 reintentos autónomos por paso, **sumando redespachos (peldaño 3) y reasignaciones (peldaño 4)**; agotados, el paso queda EN CONSULTA con su causa registrada y el árbitro lo reporta como estado — nunca como pedido de aprobación a Sergio, salvo que calce en los dos únicos casos de `protocolo_resolucion_contingencia` (crítico de la lista cerrada · gesto físico suyo), donde se escala de inmediato.

**Excepción tipada (tras el peldaño 1):** si la causa indagada con evidencia es un límite de proveedor verificado (429, CAPTCHA, `connector_rate_limited`) — y solo en ese caso — se salta directo al peldaño 5: redespachar o reasignar contra el mismo proveedor condenado solo quema el tope. Si el paso no declara `ruta_alterna`, el salto va al peldaño 6, con el paso EN CONSULTA. El salto queda registrado en el acta como salto por causa externa verificada y no consume reintentos de los peldaños 3–4, porque no los ejecuta.

**Prohibido para el árbitro:** detener el proceso entero por un solo paso · declarar cumplido un paso sin evidencia · esperar sin reloj · repetir la misma intervención sin cambio material (eso también es bucle).

## Regla de retome — protocolo AgentDebug (adoptada el 2026-12-06)

Referencia: AgentDebug (arXiv:2509.25370) — diagnosticar el error crítico más temprano y reanudar desde ese punto rinde +24 % de tareas totalmente correctas y hasta +26 % de recuperación relativa frente a reiniciar. Adoptada por Sergio («dale», 2026-12-06 21:53 PT; acta de adopción de papers n.º 1).

**Toda reanudación — redespacho, reasignación o ruta alterna de la escalera — parte del error crítico MÁS TEMPRANO de la cadena, no desde cero ni desde el último paso:**

1. Antes de redespachar, el diagnóstico del peldaño 1 identifica el error crítico más temprano: el primer punto donde la cadena se desvió, no el síntoma donde se detuvo.
2. La reanudación parte desde ese punto, con todo lo verificado ANTES de ese punto intacto: los pasos cumplidos con evidencia no se reejecutan ni se reverifican.
3. Lo posterior al error se rehace solo en la medida en que dependa del punto corregido; lo independiente y verificado se conserva.
4. El acta registra: error crítico identificado, paso desde el que se retoma y qué se conservó intacto.

Reiniciar una tarea o un paso desde cero sin haber diagnosticado el error crítico más temprano es una violación de esta regla, salvo que el diagnóstico demuestre que el error está en el primer paso.

## El reloj de demora

- Cada paso tiene su ventana en el manifiesto; **la causa de toda demora se investiga al 50 % de la ventana**, no al vencer.
- Ninguna espera es infinita: toda espera tiene hora de vencimiento y acción al vencer (la escalera de arriba).
- Ante señal de límite de un proveedor (429, CAPTCHA, `connector_rate_limited`) no se fuerza: manda el plazo del proveedor y se sigue por la escalera de relevos — el proceso avanza por otra ruta, no se detiene a esperar la cuota.

## Regla del porcentaje medido — GENERAL, para toda tarea y toda superficie (orden de Sergio, 2026-12-03 12:00 PT)

Sergio, textual: «Corrige el error de manera permanente en el skill y en el script. No de manera puntual sino de manera general para que no vuelva a pasar en ninguna tarea.» · «No solo para las tareas que están ahorita sino para cualquier tarea que aparezca en el space.»

**Ningún porcentaje de avance se muestra, se reporta ni se guarda sin medición contra la fuente.** El porcentaje se calcula SOLO desde los pasos cumplidos con evidencia de cierre verificada, sobre el total de pasos de la tarea. Queda prohibido:

- presentar como avance un porcentaje **inicial, estimado o heredado** que nadie midió;
- dejar un porcentaje **congelado** mientras la tarea avanza o se detiene;
- subir un porcentaje «a ojo» sin declarar su medición (pasos cumplidos / pasos totales y la evidencia).

Si no hay medición, se declara **«sin medir»** — nunca un número. La regla rige para TODA tarea, presente o futura, y en TODA superficie donde un avance se vea o se afirme: el panel de tareas del Space, las actas, los reportes a Sergio y cualquier ficha o tablero. Caso fundacional (2026-12-03): el panel mostró 40 % en el pulido del sistema Research — era la cifra inicial de la ficha, nunca medida; la medición del árbitro contra los 5 pasos del manifiesto dio 20 % (P1 ≈90 %, P2–P5 en 0 %).

**Aplicación mecánica:** (1) el script `arbitro.py` RECHAZA todo manifiesto que declare `progreso_porcentaje` sin su `medicion_progreso` coincidente (pasos cumplidos con evidencia / pasos totales); la ficha imprime el progreso medido o «sin medir». (2) Quien actualice un avance (Jarvis, un coordinador, el ciclo continuo) declara su medición en el mismo acto; sin medición, no toca el número. (3) La aplicación de esta regla a las fichas del panel de tareas — el deber de cada frente de registrar la medición en la ficha con la acción `settaskmeasurement` en el mismo acto en que cierra un paso, el señalamiento como hallazgo visible de toda ficha activa sin medición en cada apertura y la revisión de consistencia del panel — vive en el documento del panel: `~/workspace/panel-tareas-sistema/reglas-medicion-panel.md`.

## Base de medición declarada — TODA tarea nace con su base (orden de Sergio, 2026-12-03 13:08 PT: «corrige permanentemente»)

La regla del porcentaje medido dice contra qué NO se puede contar; esta regla fija contra qué SÍ se cuenta: **toda tarea nace con su BASE DE MEDICIÓN declarada** — su propio plan, su manifiesto de vigilancia o su lista de cierre firmada — y su avance se cuenta siempre contra esa base (pasos/condiciones cumplidos con evidencia verificada ÷ total de la base). Las tareas paraguas se miden contra su definición de cierre firmada, condición por condición, NUNCA sumando las listas que las componen. Sin base declarada no hay denominador legítimo: hay hallazgo, no porcentaje — y jamás se inventa el denominador. El desarrollo completo para las fichas del panel (la base nombrada en el detalle de la ficha, el señalamiento por pasada hasta que la base quede declarada, la actualización de la medición en el mismo acto en que cambia su base y el caso fundacional de Pyme IO) vive en `~/workspace/panel-tareas-sistema/reglas-medicion-panel.md`.

## El acta de la tarea

Cada tarea vigilada lleva su acta (en el expediente del frente dueño), actualizada **en el mismo acto** de cada revisión e intervención (sincronización transaccional): tarea e id · ejecutor · árbitro · lista de pasos con su estado y su evidencia · intervenciones con hora, señal que las disparó, peldaño aplicado y resultado. Un cierre sin acta actualizada no es un cierre.

## Fronteras entre los tres árbitros (B11)

El texto B11 de fronteras entre árbitros vive en su **sede única: la skill `board_interno`** (§ «Fronteras entre los tres árbitros»), que es la copia que manda (L-11, Board Interno 2026-12-04); esta skill lo cita con puntero y no lo reimprime.

## Reparto con las skills vecinas (sin duplicar)

- **`arbitro_universal`** juzga PIEZAS y entregables terminados antes de que salgan (si no pasa, no sale). Este árbitro vigila PROCESOS en marcha. Una pieza puede pasar por ambos: el de proceso mientras se produce; el universal antes de entregarse.
- **`guardian_sistema`** (función de vigilancia de ausencias heredada de la derogada `vigilancia_de_silencio`) detecta AUSENCIAS de lo que debía ocurrir en trabajos programados (cron, guardianes, slots) y reporta; no interviene dentro de una corrida. Este árbitro actúa EN VIVO dentro de la tarea y SÍ interviene. Si una tarea vigilada es además un trabajo programado, la de silencio vigila que la corrida exista; el árbitro, que sus pasos avancen. **Criterio de traspaso:** existe registro de inicio de la corrida → manda el árbitro de proceso; no existe → manda `guardian_sistema`. Registro de inicio = la primera entrada fechada del acta de la tarea; sin acta abierta no hay registro.
- **`protocolo_resolucion_contingencia`** es la LEY que el árbitro aplica: define problema, filtro de declaración, reloj general y resolución autónoma. El árbitro no redefine nada de eso: lo ejecuta con nombre y tarea asignados.
- **Regla anti-deriva del ciclo continuo (Pyme IO):** es el caso particular de esta skill sobre un frente concreto (lista firmada sin constructor vivo = deriva). El árbitro de proceso es la forma general; el ciclo continuo sigue rigiendo su frente con su trigger objetivo.
- **Vigía Enjambre (RAS):** dentro de una corrida en modo Enjambre, el vigía vigila las UNIDADES (unidad dormida → reasignación en la misma corrida) y reporta al árbitro de la TAREA, que vigila el conjunto y la ruta crítica. No se duplican: unidad ≠ tarea. **Precedencia:** el vigía actúa dentro de su unidad; la `ruta_alterna` del manifiesto de la tarea la ejecuta solo el árbitro de la tarea — nunca intervienen los dos sobre el mismo objeto, ni siquiera cuando una unidad coincide con un paso.

## Límites del árbitro

- No sustituye al ejecutor: no ejecuta los pasos en su lugar (redespacha y reasigna; no absorbe la tarea).
- No aprueba lo que exige firma de un board o mini board, ni firma listas: vigila que el proceso llegue a esa firma, no la otorga.
- Lo irreversible sigue en serie y verificado, con su aprobación expresa donde la norma la exige: el árbitro no lo paraleliza ni lo salta «para que no pare» — que no pare no significa que se salte compuertas.
- **Solo Sergio detiene una tarea**, por orden expresa. Ni el árbitro, ni un bloqueo, ni otro frente la detienen.
- Si el árbitro mismo cae o deja de revisar, eso es una señal de intervención sobre la tarea: su relevo entra en la misma corrida (la vigilancia también se vigila).

## El script

`~/workspace/arbitro-de-proceso/arbitro.py` — la compuerta del método: valida el manifiesto de vigilancia JSON (tarea, ejecutor, árbitro distinto del ejecutor, entrada al régimen por cualquiera de los criterios de esta skill — el criterio de pasos son pasos declarados: la dependencia entre pasos no es verificable por el script —, `acta` y `origen` declarados, evidencia de cierre con su `fuente_evidencia` por paso, `critico` booleano estricto y ruta alterna en los críticos, medición anclada a los pasos reales) y emite la ficha de vigilancia (con el nivel calculado) + el checklist del árbitro. Sin manifiesto válido no hay despacho de la tarea.

```bash
python3 ~/workspace/arbitro-de-proceso/arbitro.py manifiesto.json          # valida y emite la ficha
python3 ~/workspace/arbitro-de-proceso/arbitro.py manifiesto.json --json   # ficha en JSON
```

## El vigilante autónomo — el script que vigila que el proceso no pare (corrección de Sergio, 2026-12-03)

**Corrección del dueño (2026-12-03, tras la falla de la demo dormida 19 minutos sin que ningún vigilante actuara): «No puede ser tú el vigilante de nada.»** El vigilante permanente NO es Jarvis ni un agente: es un **script autónomo con temporizador** — `~/workspace/arbitro-de-proceso/vigia.py` — que mide, detecta y actúa solo. El agente árbitro de esta skill sigue existiendo para el juicio dentro de una corrida (indagar causas con contenido, juzgar evidencia, llevar el problema al mini board); el script es la capa que garantiza que la vigilancia OCURRA cada 5 minutos aunque nadie esté mirando.

**Cómo corre:** la cadena vigía → ejecutor está construida y probada (2026-12-04). Corre por temporizador cada 5 minutos **cuando el job está de alta** — el alta la hace la dirección con la especificación exacta de `~/workspace/arbitro-de-proceso/RELOJ-Y-EJECUTOR.md` — y, mientras un frente no tenga su job, en pasadas manuales con el comando equivalente de ese mismo documento (sin job de alta no se afirma que corre solo). Siempre sobre los manifiestos vigentes en `~/workspace/arbitro-de-proceso/manifiestos-activos/` (más los directorios extra declarados en `vigia.json`). Toda corrida que nace bajo esta skill deposita su manifiesto ahí; sin manifiesto en esa carpeta, el script no la ve — depositarlo es parte del despacho.

**Qué hace (mecánico, sin intervención humana):**
- Valida cada manifiesto con `arbitro.validar`: el inválido se registra como hallazgo y no se vigila.
- Mantiene por tarea su estado en `vigia-estado/<tarea_id>.json`: inicio de cada paso, último avance verificado (mtime más reciente dentro de la `fuente_evidencia` del paso), huella del estado, verificaciones idénticas consecutivas, peldaño alcanzado y reintentos consumidos.
- Cierra un paso solo por su `evidencia_cierre_ruta` declarada (ruta o glob, con mtime posterior al inicio del paso); sin esa ruta, vigila el avance y el cierre lo registra el ejecutor en el estado.
- Detecta las señales medibles de esta skill: sin avance al 50 % de la ventana · ventana vencida · anti-bucle de 3 estados idénticos · paso saltado · evidencia envejecida · estado divergente · cierre sin evidencia · y su propia señal 8 (hueco entre sus corridas mayor que 2 cadencias con tareas activas).
- Actúa por la escalera sin esperar a nadie: indaga la causa con los datos crudos medidos (queda en el registro) y emite la ORDEN literal del peldaño siguiente en `vigia-ordenes/pendientes/` — EMPUJAR → REDESPACHAR → REASIGNAR → RUTA_ALTERNA → EN_CONSULTA, un peldaño por corrida mientras el paso siga sin avance, con el tope de 3 reintentos (peldaños 3+4) de esta skill.
- Las órdenes las consume `~/workspace/arbitro-de-proceso/ejecutor.py`: valida cada una contra el esquema del vigía, asienta el consumo en `ejecutor-registro.jsonl`, la encola para transmisión en `vigia-ordenes/cola-transmision.jsonl` y la mueve a `vigia-ordenes/ejecutadas/` con su bloque `resultado_ejecutor`. Es idempotente (lo consumido no se reconsume) y lo malformado se consume como rechazado, con sus errores asentados — ninguna orden queda rebotando en pendientes/ ni desaparece sin asiento.
- Escribe todo en su registro append-only `vigia-registro.jsonl` y anexa cada revisión/intervención al acta de la tarea (si el `acta` del manifiesto es un .md existente) en el mismo acto.

**Qué NO hace (declarado, sin prometer de más):**
- No envía mensajes a agentes por sí mismo: un script no tiene canal con los subagentes. Emite las órdenes literales en la carpeta de órdenes; el ejecutor las consume, registra y encola, y el job temporizador las transmite tal cual (empuje o redespacho) y asienta la transmisión en la orden ya archivada en `vigia-ordenes/ejecutadas/`. La detección, la decisión y el texto son del vigía; el consumo, del ejecutor; el temporizador solo transmite.
- No juzga el contenido de la evidencia (eso es del árbitro-agente y de `arbitro_universal`): mide existencia y frescura en la fuente, que es lo que las señales 1, 7 y 9 definen como medible.
- No cierra tareas ni sustituye la verificación terminal del árbitro-agente; detecta el cierre sin evidencia y lo deja actuado por la escalera.
- No escala a Sergio: su orden EN_CONSULTA pide reportar el problema como ESTADO al chat dueño, nunca como pedido de aprobación, salvo los dos casos cerrados de `protocolo_resolucion_contingencia`.

**Pruebas de nacimiento (2026-12-03, expediente `~/workspace/arbitro-de-proceso/vigia-autonomo-2026-12-03/`):** corrida sana sin disparos · unidad simulada dormida detectada al 83 % de su ventana con indagación registrada, orden EMPUJAR emitida y, al seguir dormida, REDESPACHAR en la corrida siguiente · primera corrida sobre las corridas vivas (Enjambre de la demo y board de prompts) sin falsos positivos. La revisión externa del diseño quedó encargada a Gemini con el paquete completo (vía web, por orden del dueño de no gastar API).

**Consumo probado (2026-12-04, ítem B4 de la revisión del sistema):** pasada completa en sandbox — el vigía detecta la unidad dormida, emite la orden EMPUJAR y el ejecutor la consume (asiento en `ejecutor-registro.jsonl`, entrada en la cola de transmisión y orden archivada en `ejecutadas/` con su resultado); segunda corrida del ejecutor sin reconsumo; orden malformada consumida como rechazada con sus errores; asiento de transmisión verificado. Expediente: `~/workspace/arbitro-de-proceso/vigia-autonomo-2026-12-03/pruebas/ejecutor/`. El temporizador queda especificado en `RELOJ-Y-EJECUTOR.md`, pendiente de alta por la dirección.

## Base metodológica

**B8 · Árbitro de proceso.** El vigía que comprueba paso a paso que un proceso no se detiene se asienta en el **patrón watchdog / latido (heartbeat)**, práctica documentada en sistemas distribuidos: un supervisor independiente vigila señales periódicas de vida y actúa (redespacha, reasigna o aplica la ruta alterna) cuando la señal falta. Base rastreada en el acta t287, §3-B8. Asentado por la tarea 288 (2026-12-08); no cambia ningún método.
