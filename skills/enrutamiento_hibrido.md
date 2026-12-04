# Enrutamiento híbrido — la puerta única de la casa

Toda delegación a una IA externa o a un conector pasa por esta skill: clasifica la petición, aplica la exención trivial y el filtro mecánico, y declara la ruta (primario + contingencias + presupuesto) con el procedimiento ÚNICO del gestor — p. ej. «¿a qué IA le encargo esto?», «pásalo por la puerta», «enruta esta tarea». NO usar para juzgar entregables (rige `arbitro_universal`), ni para la gestión del panel en sí (rige `gestor_ias_conectores`, dueño de la matriz), ni para distribuir skills (rige `distribucion_optima_al_board` sobre la ruta que esta skill declare).

## Origen

Arquitectura de enrutamiento híbrido v2 destilada (2026-12-03, adaptada de las láminas de HPE Private Cloud AI por orden de Sergio; revisada por dos agentes independientes y destilada por el integrador), aplicada el 2026-12-04 por orden suya: «crea los flujos, los skills, los protocolos y los scripts». Piezas del sistema:

- **Documento rector:** `~/workspace/board-arquitectura/files/arquitectura-enrutamiento-hibrido-v2-destilada.md`
- **Flujo operativo:** `~/workspace/board-arquitectura/files/flujo-enrutamiento-hibrido-v1.md` (los 7 pasos)
- **Protocolo:** `~/workspace/board-arquitectura/files/protocolo-puerta-unica-v1.md` (12 artículos)
- **Script:** `~/workspace/board-arquitectura/programas/enrutador.py` con su tabla `enrutador-asientos.json` — ejecuta la lógica de la puerta y devuelve la ruta declarada; su autoprueba (`--test`) es la evidencia de que la lógica corre.

## La regla en una frase

**Ninguna delegación externa salta la puerta: exención si es trivial, scripts si es mecánica, y si va a una IA, va con ruta declarada — primario, contingencias y presupuesto único declarado en tokens antes de ejecutar y contrastado contra la cuota viva verificada en la matriz; la puerta declara y contrasta — no reserva ni descuenta cuota — por el procedimiento del gestor.**

## El procedimiento (resumen operativo; el detalle vive en el flujo)

1. **Petición** — los crons nacen autónomos (plantilla + validadores); Jarvis clasifica solo lo que él despacha.
2. **¿Trivial?** Petición de un paso, con cierre inmediato, sin espera externa ni segundo agente → ejecución directa, sin puerta.
3. **¿Mecánica?** Lo que un script puede hacer lo absorbe la capa de scripts ANTES de asignar asiento; de una tarea mixta solo viaja a la IA la parte de juicio.
4. **Ruteo** — el procedimiento de 5 pasos del gestor, sin duplicarlo: clasifica y carga la skill rectora → elegibilidad (modalidad, contexto, salud en la matriz, **saneamiento de datos**) → primario por función asignada (el puntaje desempata) → contingencias B y C + presupuesto único **declarado en tokens** (`presupuesto_req`) antes de ejecutar y contrastado contra la cuota viva verificada en la matriz (la puerta declara y contrasta — no reserva ni descuenta cuota). El `enrutador.py` ejecuta esta lógica y su salida es la evidencia del paso; el registro de la llamada es el paso 5 del gestor y vive en el cierre (paso 7).
5. **¿Se parte?** Si admite unidades independientes → Enjambre, con el presupuesto del paso 4 como presupuesto del manifiesto. Si no → ejecución directa con el paquete completo en un envío, con acuse verificado.
6. **Ejecución vigilada** — árbitro de proceso si es multipaso; freno compartido ante límites (relevo, jamás fuerza); **fallo total**: relevo válido (nivel mínimo + familia del árbitro intocables) — y dentro del ámbito de `provider_quota_contingency_ladder` (flujos de publicación y todo rol del board) manda su escalera: buscar otra forma viva → reemplazar al 100 % → si no es reemplazable, excluir y cerrar sin la función; nada queda estacionado a la espera de que un proveedor se libere, y solo el fallo de los tres niveles de un rol escala a Sergio. El diferido con estado y hora de reintento subsiste solo fuera de ese ámbito y solo con bloqueo externo verificado y nombrado, reportado a Sergio como estado si es urgente, no como pedido de aprobación, salvo los casos cerrados de `protocolo_resolucion_contingencia`.
7. **Cierre** — resultado verificado contra su listón, **reconciliación de costo** (real vs presupuesto; «sin medir» cuando no hay cifra) y registro en el gestor (el paso 5 del procedimiento: registro de la llamada al cierre, con la comparación real vs presupuesto). El hogar del registro de cierre es `ledger.py` (`hidden_files/ledger/corridas.jsonl`) y la medición es `medidor.py`: quien cierra la corrida anota ahí el real vs presupuesto, o «sin medir». Sin cableado automático nuevo.

## Reglas duras

- **Una sola fuente de datos vivos:** puntajes, cuotas y salud viven SOLO en la matriz del gestor. La tabla del script (`enrutador-asientos.json`) es una foto fechada para ejecutar la lógica: declara su fecha y se refresca desde la matriz. La salida del script es la evidencia del paso 4 solo con la foto al día; si su fecha es vieja, el script lo advierte y la ruta se verifica en vivo contra la matriz antes de afirmarse. El refresco de la foto es de Jarvis: en cada reevaluación quincenal y en el mismo acto en que la matriz registre un cambio de salud o cuota. La ruta declarada vale para la jornada mientras la foto y la salud no cambien.
- **La función manda, el puntaje desempata.** Ningún ranking — interno o externo — rutea solo.
- **Datos sensibles no cruzan la puerta hacia fuera:** con datos de la norma 16, la ruta es interna (Jarvis o scripts), sin excepción por precio o velocidad.
- **Costo $0:** ruta que pide pago = ruta caída; se releva. Pagar exige orden expresa de Sergio.
- **Sin presupuesto no hay despacho; sin registro no hay cierre.**

## Cuándo NO

- Tareas triviales (exención del paso 2): ejecutar directo.
- Trabajo interno que no delega a ninguna IA ni conector externo: esta skill no gobierna la ejecución interna, solo la puerta de salida.
- Actos irreversibles con compuerta propia (publicar, pagar, borrar, postular): la puerta declara la ruta; la ejecución final pasa por la skill y el canal dueños, una sola vez.

## Relación con las skills vecinas

- `gestor_ias_conectores` — dueño de la matriz y del procedimiento de ruteo: esta skill lo ejecuta enmarcado en el flujo de 7 pasos; no lo reimprime ni lo sustituye.
- `enjambre_de_agentes` — el patrón del paso 5; el presupuesto de corrida declarado en el paso 4 es su techo y se reparte por unidad en el manifiesto, cuya declaración por unidad la exige `enjambre.py`.
- `arbitro_de_proceso` — la vigilancia del paso 6 en tareas multipaso.
- `contexto_completo_prompts` — el paquete de todo encargo que cruza la puerta (protocolo primario).
- `token_efficient_flow` — el criterio de costo de cada decisión de ruta.
- `provider_quota_contingency_ladder` — la escalera de relevos cuando una ruta cae por cuota.
