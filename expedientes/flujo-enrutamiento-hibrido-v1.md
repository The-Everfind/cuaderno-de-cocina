# Flujo de enrutamiento híbrido — v1 (operativo)

**Fecha:** 2026-12-04 · **Rector:** `arquitectura-enrutamiento-hibrido-v2-destilada.md` · **Skill operativa:** `enrutamiento_hibrido` · **Script:** `~/workspace/board-arquitectura/programas/enrutador.py`
Este flujo es la secuencia operativa única de toda petición no trivial que sale hacia una IA externa, un conector o la flota. El procedimiento de ruteo del gestor (5 pasos) vive DENTRO del paso 4 de este flujo: no hay dos procedimientos.

## Los 7 pasos

### Paso 1 — Petición
- **Actor:** Sergio (chat/voz), un frente interno, o un cron.
- **Regla:** los crons nacen autónomos (manifiesto desde la plantilla, validado por `arbitro.py`, vigilados por `vigia.py`): no pasan por un agente en serie. Jarvis clasifica solo los encargos que él despacha.
- **Salida:** la petición formulada, con su frente dueño identificado.

### Paso 2 — ¿Trivial?
- **Prueba:** ¿es de un paso, con cierre inmediato, sin espera externa ni segundo agente?
- **Sí →** ejecución directa, sin puerta ni verificaciones. **Evidencia de cierre:** el resultado mismo.
- **No →** paso 3.

### Paso 3 — ¿Mecánica?
- **Prueba:** ¿puede hacerla un script determinista (conteos, hashes, diffs, publicaciones al repo, validaciones de manifiesto, procesamiento de datos, llamadas API sin juicio)?
- **Sí →** la capa de scripts la absorbe (`distribuir.py`, `sync_repo_board.py`, `vigia.py`, `arbitro.py`, `enjambre.py`, conectores). Si solo una PARTE es mecánica, esa parte va a scripts y solo el juicio sigue al paso 4.
- **No →** paso 4.

### Paso 4 — Ruteo (el procedimiento del gestor, íntegro)
1. **Clasifica** la tarea y carga su skill rectora de disco; declara el nivel mínimo exigible y el listón.
2. **Elegibilidad:** modalidad (texto/visión — todo plan gratuito es SOLO TEXTO, excepción Gemini-web), contexto, persistencia, salud del proveedor en la matriz **y saneamiento de datos** (norma 16: lo sensible nunca sale; tier gratuito = superficie pública).
3. **Primario por la matriz:** la función asignada manda; el puntaje desempata entre elegibles.
4. **Contingencias + presupuesto:** planes B y C vivos, y UN presupuesto de cuota por corrida, **reservado** contra el contador del asiento al declarar la ruta.
5. El **script `enrutador.py`** ejecuta esta misma lógica sobre la tabla de asientos y devuelve la ruta declarada; su salida es la evidencia del paso.
- **Salida:** ruta declarada (primario + B + C + presupuesto + nivel), asentada antes de ejecutar.

### Paso 5 — ¿Se parte?
- **Prueba (Enjambre):** ¿admite unidades independientes con verificación completa del conjunto, y partir cuesta menos que la serie?
- **Sí →** manifiesto validado por `enjambre.py`, despacho consolidado, un solo integrador; el presupuesto del paso 4 ES el presupuesto del manifiesto.
- **No →** ejecución directa por el recurso asignado, con el paquete completo de `contexto_completo_prompts` en un solo envío.

### Paso 6 — Ejecución vigilada
- Árbitro de proceso si la tarea es multipaso (manifiesto de vigilancia); vigía de unidades si es Enjambre.
- **Freno compartido:** ante 429, CAPTCHA o límite de plan → relevo por la escalera declarada, jamás reintento en caliente.
- **Fallo total** (ningún elegible vivo): rige la §5 de la arquitectura — relevo válido (nivel mínimo + familia del árbitro) o diferido con estado y hora de reintento; lo urgente se reporta a Sergio como estado en el mismo acto.

### Paso 7 — Respuesta y cierre
- Resultado verificado contra su listón (árbitro universal si el producto sale de la casa).
- **Reconciliación de costo:** gasto real vs presupuesto; tokens reales cuando el proveedor los da; lo no medible se declara «sin medir».
- **Registro:** la llamada queda asentada (ruta, modelo, skill rectora, resultado) y todo relevo actualiza la matriz en el mismo acto. La reserva de cuota se libera.
- La mejora descubierta se asienta en su skill dueña (regla lateral permanente, no paso del flujo).

## Evidencia por paso (qué prueba que el paso ocurrió)

| Paso | Evidencia |
|---|---|
| 2 | La clasificación trivial/no trivial queda en el acta o en el registro de la corrida |
| 3 | El script o conector que absorbió la parte mecánica, con su salida |
| 4 | La salida del `enrutador.py` (ruta declarada) o la declaración equivalente en el acta |
| 5 | El manifiesto validado (salida 0 de `enjambre.py`) o la constancia de ejecución directa |
| 6 | El acta de la tarea con las revisiones del árbitro / el registro del vigía |
| 7 | El registro de la llamada en el gestor + la línea de reconciliación (real vs presupuesto o «sin medir») |
