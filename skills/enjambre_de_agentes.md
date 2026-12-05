# Enjambre — agentes en paralelo, un solo integrador

Sistema general de ejecución paralela ordenado por Sergio el 2026-12-03 («Que muchos agentes realicen tareas en paralelo y luego las integren como una gpu» · «hazle un script y skill y preséntalo al board para uso de cualquier tarea que pida para hacerla más rápido»). Nombre: **Enjambre** (antes «GPU — Grupo Paralelo Unificado»; renombrado por Sergio el 2026-12-03: «GPU» se confundía con una GPU real). Diseño completo: `~/workspace/enjambre-de-agentes/diseno-enjambre-v1.md`. Script de compuerta: `~/workspace/enjambre-de-agentes/enjambre.py`. Usar para CUALQUIER encargo no trivial de Sergio que admita partirse en unidades independientes — construcción, investigación, auditoría, producción de piezas, migraciones — p. ej. «termina todo esto», «hazlo rápido», «avanza con todas las tareas pendientes en paralelo». NO usar para tareas cortas de un solo paso (coordinar costaría más que ejecutar), ni para multiplicar actos irreversibles (pagos, borrados, publicaciones finales), cuya ejecución es una sola por su canal dueño.

## La idea en una frase

Muchos agentes pequeños, cada uno dueño exclusivo de su pedazo y de su memoria, y **un solo integrador** que compone el resultado — si dos núcleos escribieran el mismo punto a la vez, el resultado saldría corrupto.

## Cuándo entra (las tres condiciones, todas)

1. La tarea se puede partir en **unidades independientes**: cada una con insumos, archivos/datos exclusivos, producto y prueba de cierre declarables por escrito.
2. El conjunto tiene una **verificación completa** que el integrador puede correr tras cada unión (batería, compuerta, revisión contra la fuente).
3. Partir + despachar + integrar cuesta menos que ejecutar en serie. Si no, se ejecuta directo.

## Los pasos (en orden, sin saltarse la compuerta)

1. **Manifiesto.** El director escribe el manifiesto JSON de la corrida: tarea, `recursos_compartidos` (todo lo que más de una unidad tocaría: archivo central, documento dueño, fuente de estado, base común, canal) y `unidades[]`, cada una con `id`, `objetivo`, `insumos` (rutas exactas), `archivos_exclusivos`, `datos_exclusivos`, `producto`, `prueba_cierre` (con vara en cifras), `presupuesto` (qué toca, cuánto cuesta, cuánto tarda su verificación — **sin presupuesto declarado no se despacha**, como un bloque no entra a un SM si sus recursos no caben) y, si aplica, `parches_a_compartidos` (cambios descritos y sellados que SOLO el integrador aplica), `particion` (frente al que pertenece, con datos separados por partición) y `depende_de` (ids que deben integrarse antes). El script es el **planificador** del sistema: reparte las unidades según su presupuesto y mantiene la cola — ningún agente elige su tarea ni se autoasigna.
2. **Compuerta del script.** `python3 ~/workspace/enjambre-de-agentes/enjambre.py validar <manifiesto.json>` debe salir en 0 ANTES de despachar nada. El script rechaza: dos unidades con el mismo archivo o dato, una unidad tocando un recurso compartido, unidad sin prueba de cierre ni presupuesto, ids duplicados, dependencias inexistentes o circulares, y las violaciones de la **clase unificada de recursos de estado/servicio** (board del sistema 2026-12-03): cada unidad puede declarar `recursos_estado_servicio` como «clase:nombre» con subclases `mutex` · `servicio` · `semi-compartido` · `shared-read`; el mismo recurso en dos unidades debe pasar a compartido serializado por el integrador, y un `shared-read` exige versión sellada idéntica en todas las unidades que lo leen («shared-read:nombre@vN» — versiones distintas = deriva = rechazo). La tarea declara además su `modo_verificacion` (`completa` por defecto; `escalonada` solo con `reconstruccion_pre_union: true`, y el validador lo exige) y su `rollback` (`checkpoint` por defecto, o `regla-minima` declarado). Manifiesto rechazado = se re-parte la tarea, no se despacha.
3. **Pre-vuelo por unidad** (de `protocolo_resolucion_contingencia`, afinamiento 2026-12-03): cada encargo declara directorio exacto, autorización vigente citada con fecha y texto si el trabajo la requiere, y ruta alterna ante marca de riesgo de la plataforma (rutas exactas sin reconocimiento abierto del árbol, copias no marcadas, o EN CONSULTA sin detener la flota).
4. **Despacho consolidado.** Un agente por unidad, un solo envío por núcleo, encargo autocontenido: objetivo, insumos por ruta, exclusividades con la prohibición expresa de tocar cualquier otra cosa, producto esperado, prueba de cierre, qué NO tocar. Nada de goteo de micro-órdenes.
4-bis. **COMPUERTA DE PAQUETES (2026-12-04, estándar firmado del board de prompts):** todo encargo a otra IA desde esta skill pasa antes por ~/workspace/contexto-completo-prompts/validar_paquete.py; sin paquete válido, no hay despacho. El estándar íntegro vive SOLO en su sede única, la skill contexto_completo_prompts: esta línea es puntero y regla breve, no el texto. **DUPLICACIÓN_AUTORIZADA_MOTIVADA (L-10, 2026-12-04): autorizada solo para esta cita corta; el bloque completo vive únicamente en su sede, la skill `contexto_completo_prompts`.**
5. **Entrega sellada, sin persecución.** El núcleo entrega solo cuando su prueba propia está en verde: archivos + acta breve con cifras + **huella (hash) del producto** + parches a compartidos si los hay. El integrador detecta la entrega por ese sello — prohibido el polling entre agentes («¿ya terminaste?»). Sin prueba en verde no hay entrega, hay reporte de estado. La entrega vive en la capa de paso: estar entregada no es estar integrada.
6. **Integración de a una, reduciendo, con protocolo de reversa.** El integrador (uno solo) une en el orden de la cola que emite `enjambre.py plan`, aplica primero los parches que tocan recursos `mutex`/estado-servicio (cola de prioridad), **reduce** al unir (consolida duplicados, resuelve solapes, cuadra cifras entre unidades) y verifica según el modo declarado: `completa` = verificación completa del conjunto tras cada unión; `escalonada` = humo + incremental por unión y **completa obligatoria al cierre antes de reportar nada como cerrado**. Toda unión sigue el protocolo **checkpoint pre-unión → aplicar → verificar → confirmar o revertir al checkpoint** y re-encolar la unidad (o, en frentes con `regla-minima` declarada, revertir la unión y devolverla): una unión rota jamás queda aplicada. Conjunto en verde = unión cerrada; en rojo = la unidad vuelve a su núcleo con el fallo exacto en crudo, y las demás siguen. Si un `shared-read` cambia de versión a mitad de corrida, los snapshots de todas las unidades quedan invalidados y se re-sellan antes de integrar.
6-bis. **Vigía y reemplazo.** Un control continuo vigila las unidades: la que se traba, se degrada o queda en silencio vencido su reloj se declara dormida y su unidad pasa **entera a un reemplazo en la misma corrida**, que hereda el encargo y las preguntas pendientes. Ninguna unidad muere con su agente y ningún fallo de un núcleo detiene la flota.
7. **Sincronización transaccional.** Cada unión cerrada actualiza en el mismo acto la fuente de estado dueña del frente. La corrida cierra cuando todas las unidades están integradas y la última verificación completa está en verde — y solo entonces se reporta como terminada.

## Reglas duras

- **Exclusividad o serie:** si dos unidades tocan lo mismo, no son paralelas — se re-frontera, una va en serie, o el recurso pasa a compartido y lo toca solo el integrador. Sin excepciones ni «ya veremos».
- **El recurso compartido no lo toca ningún núcleo.** Ni «un cambio chiquito»: se entrega como parche descrito y sellado.
- **Anti-deriva:** toda lista aprobada nace con ejecutor despachado en el mismo acto, o con dueño y hora asentados en su acta. Re-verificar el mismo estado no cuenta como avance (3 ciclos idénticos con trabajo sin despachar = problema declarado, rige `protocolo_resolucion_contingencia`).
- **Problemas:** mini board primero; lo que no calza en los dos casos de intervención de Sergio queda EN CONSULTA y la flota sigue — jamás se le presenta como pedido.
- **Costo $0 y ritmo anti-límite:** rutas gratuitas verificadas; ante 429 se baja de peldaño, no se fuerza. Eficiencia de tokens: la ruta más barata que cumple el listón (rige `token_efficient_flow`).

## Cuándo NO

- Dependencia real en cadena (el insumo de B es el producto de A): B se prepara, no se despacha hasta integrar A.
- Recurso único indivisible (una sesión, una cuenta, un archivo sin frontera posible): serie sobre él, paralelo solo a su alrededor.
- Actos irreversibles o con compuerta propia (publicar, pagar, borrar, postular): el Enjambre puede preparar todo en paralelo; la ejecución final es una, por el canal y la skill dueños.
- Sin verificación completa del conjunto definible: primero se construye la vara, después se paraleliza.

## Ejemplo en miniatura (del manifiesto de ejemplo del script)

Tarea: «Informe trimestral por frentes» — compartidos: `informe-final.md` y la fuente de estado. Unidades: **ventas** (archivo exclusivo `seccion-ventas.md`, dato `tabla:ventas`, `mutex:contador-folios`, lee `shared-read:catalogo-precios@v3`) e **inventario** (`seccion-inventario.md`, `tabla:inventario`, `servicio:api-tipo-cambio`, el mismo shared-read @v3) corren en paralelo; **resumen** depende de ambas y se despacha al integrarse las dos. Cada una declara presupuesto y reloj («30 min sin avance = dormida»). El integrador detecta cada entrega por su sello, aplica los parches de inserción al informe final (primero el que toca el mutex), reduce cuadrando los totales entre secciones y corre la verificación completa tras cada unión. Si inventario hubiera declarado el catálogo @v4, el validador rechaza el manifiesto antes de despachar: deriva de contexto detectada en la compuerta, no en la integración. Manifiestos completos en `~/workspace/enjambre-de-agentes/ejemplos/`.

## Precedentes

- **Pyme IO, 2026-12-03 (fundacional, doble cara).** La cara mala: el board de web-compra firmó su lista a las 04:52 PT y ningún constructor fue despachado por ~4 horas mientras el ciclo continuo re-verificaba 210/210; al despacharse, tres constructores murieron en el primer reconocimiento por la marca de riesgo de la plataforma sobre el directorio de código, sin pre-vuelo. La cara buena: el mismo día, la flota por rutas exactas (un coordinador en serie sobre el árbol principal + frente P/V en paralelo con archivos propios + investigador WAL-G en su zona) avanzó sin pisarse, y Sergio dictó el modelo: «muchos agentes en paralelo y luego los integran como una GPU». De ahí nacen la compuerta del manifiesto, el pre-vuelo y la regla anti-deriva de esta skill.
- **El ciclo continuo como contraejemplo permanente:** un verificador que repite la misma batería en verde no es un núcleo: no produce unidades. El Enjambre mide unidades integradas, no corridas.

## Relación con otras skills

- `protocolo_resolucion_contingencia` rige los problemas dentro de la corrida (reloj, mini board, EN CONSULTA).
- `aplicar_lista_siempre` rige la carga de reglas del dominio antes de partir la tarea.
- `token_efficient_flow` rige el costo de la corrida.
- `arbitro_universal` juzga los entregables que la corrida produzca cuando el encargo lo exija: la integración en verde no sustituye al árbitro donde éste es compuerta.

## Enmienda 2026-12-04 — Etapa opcional de deliberación

Incorporada por el veredicto **ENTRA CON CAMBIOS** del Board Interno (corrida `deliberacion-en-flujo-2026-12-04`). Texto completo y rector: `~/workspace/board-arquitectura/files/enmienda-flujo-enjambre-deliberacion-v1.md`. Reglas operativas:

- **La etapa:** comité de **5 productores de una misma familia de modelos** + **árbitro como etapa separada** que juzga por reglas y puede rechazar las cinco. Protocolo de 7 etapas (análisis independiente → congelamiento con sello → crítica cruzada → réplica → verificación externa → arbitraje → veredicto con nivel de confianza). **Tope: UN ciclo de crítica + réplica.**
- **Catálogo cerrado — solo 3 clases invocables:** (1) validaciones de arquitectura · (2) cambios de norma · (3) auditorías de sistema. Ninguna clase entra por analogía; una clase nueva solo nace de un nuevo veredicto expreso del Board Interno.
- **Compuerta de presupuesto — la etapa está CERRADA a invocación:** no existe presupuesto de tokens por invocación medido, y sin él ninguna invocación corre. Lo fija la medición de la prueba pre-registrada (experimento A/B/C + grupo D, vía única rectora); esa medición se convierte en el presupuesto permanente. La única corrida permitida antes es la propia prueba. **No declarar la etapa operativa.**
- **Congelamiento con evidencia:** archivo propio por productor, sello = hash del contenido + hora en el registro de congelamiento del expediente; ningún productor ve las demás propuestas antes de su propio sello; apertura simultánea solo con los 5 sellos.
- **Fronteras:** nunca paso obligado; prohibida en urgencias de minutos; la verificación sigue siendo la del flujo (scripts y contraste contra la fuente), nunca voto de agentes. No sustituye objetos del Board Interno ni del Árbitro Universal (contraste B11 íntegro en el documento de la enmienda, §6).
