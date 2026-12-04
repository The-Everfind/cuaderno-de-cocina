# Flujo de enrutamiento híbrido — v1 (operativo)

**Fecha:** 2026-12-04 · **Rector:** `arquitectura-enrutamiento-hibrido-v2-destilada.md` · **Skill operativa:** `enrutamiento_hibrido` · **Script:** `~/workspace/board-arquitectura/programas/enrutador.py`
Este flujo es la secuencia operativa única de toda petición no trivial que sale hacia una IA externa, un conector o la flota. El procedimiento de ruteo del gestor (5 pasos) vive DENTRO del paso 4 de este flujo: no hay dos procedimientos.

**Orden único de compuertas:** datos sensibles → exención trivial → filtro mecánico → ruteo. La compuerta de datos no la exime la trivialidad: eximir proceso no exime política de datos — una petición con datos sensibles se resuelve por la ruta interna aunque sea de un paso.

## Los 7 pasos

### Paso 1 — Petición
- **Actor:** Sergio (chat/voz), un frente interno, o un cron.
- **Regla:** los crons nacen autónomos (manifiesto desde la plantilla, validado por `arbitro.py`, vigilados por `vigia.py`): no pasan por un agente en serie. Jarvis clasifica solo los encargos que él despacha.
- **Salida:** la petición formulada, con su frente dueño identificado.

### Paso 2 — ¿Trivial?
- **Prueba:** ¿es de un paso, con cierre inmediato, sin espera externa ni segundo agente? (Definición única de exención trivial, la misma en arquitectura, protocolo y skill.)
- **Sí →** ejecución directa, sin puerta ni verificaciones. **Evidencia de cierre:** el resultado mismo.
- **No →** paso 3.

### Paso 3 — ¿Mecánica?
- **Prueba:** ¿puede hacerla un script determinista (conteos, hashes, diffs, publicaciones al repo, validaciones de manifiesto, procesamiento de datos, llamadas API sin juicio)?
- **Sí →** la capa de scripts la absorbe (`distribuir.py`, `sync_repo_board.py`, `vigia.py`, `arbitro.py`, `enjambre.py`, conectores). Si solo una PARTE es mecánica, esa parte va a scripts y solo el juicio sigue al paso 4.
- **Descubierta en ejecución →** si una tarea ya asignada a una IA resulta mecánica, se devuelve a la capa de scripts y la IA queda libre (lo que manda el art. 4 del protocolo).
- **No →** paso 4.

### Paso 4 — Ruteo (el procedimiento del gestor, íntegro)
1. **Clasifica** la tarea y carga su skill rectora de disco; declara el nivel mínimo exigible y el listón.
2. **Elegibilidad:** modalidad (texto/visión — todo plan gratuito es SOLO TEXTO, excepción Gemini-web), contexto, persistencia, salud del proveedor en la matriz **y saneamiento de datos** (norma 16: lo sensible nunca sale; tier gratuito = superficie pública).
3. **Primario por la matriz:** la función asignada manda; el puntaje desempata entre elegibles.
4. **Contingencias + presupuesto:** planes B y C vivos, y un presupuesto único por corrida, **declarado en tokens** (`presupuesto_req`): declarado antes de ejecutar y contrastado contra la cuota viva verificada en la matriz; la puerta declara y contrasta — no reserva ni descuenta cuota.
- **Instrumento:** el **script `enrutador.py`** ejecuta la lógica de los ítems 1–4 sobre la tabla de asientos y devuelve la ruta declarada; su salida es la evidencia del paso **solo si la foto de asientos (`enrutador-asientos.json`) está al día**; con la foto vieja, la ruta se verifica en vivo contra la matriz antes de afirmarse. El refresco de la foto es de Jarvis: en cada reevaluación quincenal y en el mismo acto en que la matriz registre un cambio de salud o cuota. La ruta declarada vale para la jornada mientras la foto y la salud no cambien. No es un ítem más del procedimiento: el paso 5 del gestor es el **registro** de la llamada, que vive en el cierre (paso 7 de este flujo).
- **Salida:** ruta declarada (primario + B + C + presupuesto + nivel), asentada antes de ejecutar.

### Paso 5 — ¿Se parte?
- **Prueba (Enjambre):** ¿admite unidades independientes con verificación completa del conjunto, y partir cuesta menos que la serie?
- **Sí →** manifiesto validado por `enjambre.py`, despacho consolidado, un solo integrador; el presupuesto del paso 4 es el **techo de la corrida** y se **reparte por unidad** en el manifiesto; no hay segunda declaración de corrida, y la de cada unidad — que `enjambre.py` exige — no se exime.
- **No →** ejecución directa por el recurso asignado, con el paquete completo de `contexto_completo_prompts` en un solo envío, con acuse verificado.

### Paso 6 — Ejecución vigilada
- Árbitro de proceso si la tarea es multipaso (manifiesto de vigilancia); vigía de unidades si es Enjambre.
- **Freno compartido:** ante 429, CAPTCHA o límite de plan → relevo por la escalera declarada, jamás reintento en caliente.
- **Fallo total** (ningún elegible vivo): dentro del ámbito de `provider_quota_contingency_ladder` (flujos de publicación y todo rol del board) manda su escalera — buscar otra forma viva → reemplazar al 100 % → si no es reemplazable, excluir y cerrar sin la función; nada queda estacionado a la espera de que un proveedor se libere, y solo el fallo de los tres niveles de un rol escala a Sergio. Fuera de ese ámbito, y solo con bloqueo externo verificado y nombrado, rige la §5 de la arquitectura — relevo válido (nivel mínimo + familia del árbitro) o diferido con estado y hora de reintento; lo urgente se reporta a Sergio como estado en el mismo acto, no como pedido de aprobación, salvo los casos cerrados de `protocolo_resolucion_contingencia`.

### Paso 7 — Respuesta y cierre
- Resultado verificado contra su listón (árbitro universal si el producto sale de la casa).
- **Reconciliación de costo:** gasto real vs presupuesto; tokens reales cuando el proveedor los da; lo no medible se declara «sin medir».
- **Registro:** la llamada queda asentada (ruta, modelo, skill rectora, resultado) y todo relevo actualiza la matriz en el mismo acto. Es el paso 5 del procedimiento del gestor — registro de la llamada al cierre, con la comparación real vs presupuesto de la reconciliación de arriba. El hogar del registro de cierre es `ledger.py` (`~/workspace/board-arquitectura/hidden_files/ledger/corridas.jsonl`) y la medición es `medidor.py`: quien cierra la corrida anota ahí el real vs presupuesto, o «sin medir». Sin cableado automático nuevo.
- La mejora descubierta se asienta en su skill dueña (regla lateral permanente, no paso del flujo).

## Evidencia por paso (qué prueba que el paso ocurrió)

| Paso | Evidencia |
|---|---|
| 2 | La clasificación trivial/no trivial queda en el acta o en el registro de la corrida |
| 3 | El script o conector que absorbió la parte mecánica, con su salida |
| 4 | La salida del `enrutador.py` (ruta declarada, con la foto al día; con la foto vieja, la verificación en vivo contra la matriz) o la declaración equivalente en el acta |
| 5 | El manifiesto validado (salida 0 de `enjambre.py`) o la constancia de ejecución directa |
| 6 | El acta de la tarea con las revisiones del árbitro / el registro del vigía |
| 7 | El registro de la llamada en el gestor + la línea de reconciliación (real vs presupuesto o «sin medir») |
