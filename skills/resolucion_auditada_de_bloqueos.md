# DEROGADA — resolucion_auditada_de_bloqueos (2026-12-07)

**DEROGADA el 2026-12-07 — fusionada en `protocolo_resolucion_contingencia` (tarea 230, Flujo Delta v1.0.0). NO INVOCAR.** Esta copia del repositorio queda solo como registro histórico; el texto original se conserva intacto debajo.

---

# Resolución auditada de bloqueos — ninguna tarea se queda parada sin alternativa auditada

Cuando una tarea encargada tiene problemas para ejecutarse — un bloqueo, un error repetido, una ruta que no llega — se buscan alternativas para resolver el problema, la resolución propuesta la revisa y audita otra IA (u otras) antes de adoptarla, y solo si ni aun así aparece una solución idónea se consulta a Sergio, siempre indicándole las soluciones posibles — p. ej. «la tarea chocó con X, ¿qué hacemos?» o «esto no sale por la ruta normal». NO usar para el juicio de entregables (rige `arbitro_universal`) ni para la cuota de un proveedor (rige `provider_quota_contingency_ladder`).

## La regla (orden de Sergio, 2026-11-29)

Ninguna tarea se reporta «bloqueada» a la primera. Ante un problema de ejecución: (1) se buscan alternativas reales; (2) la resolución candidata se somete a revisión y auditoría de otra u otras IAs, para encontrar la solución idónea — no la primera que ocurre; (3) si ninguna solución supera la auditoría **y ninguna IA del board puede resolver el tema**, recién entonces se consulta a Sergio, y la consulta lleva las soluciones posibles evaluadas, nunca el problema solo — orden de Sergio, 2026-11-30: «Yo solo intervengo si ninguna IA (board) no puede solucionar el tema. En ese caso recién me consultas.» Operativiza el protocolo primario «toda tarea encargada se termina» (MEMORY.md): el protocolo fija el deber; esta skill fija el camino.

> **REGLA ÚNICA DE ESCALADA — CUÁNDO ENTRA SERGIO (B12, fijada el 2026-12-04; texto idéntico en esta skill y en `protocolo_resolucion_contingencia`):** Sergio entra SOLO en dos casos: (1) el caso calza en la lista cerrada del protocolo de resolución — dinero/fondos · credenciales/seguridad · exposición legal · salud · pérdida irreversible · plazo duro con daño equivalente — o exige el gesto físico que solo él puede hacer; (2) el board (mini board primero, board completo después) agotó sus soluciones **y** el caso, además, calza en esa misma lista cerrada. Todo lo demás — incluido lo que el board no logra resolver fuera de la lista — queda **EN CONSULTA**: el trabajo sigue en paralelo y a Sergio se le reporta como estado, nunca como pregunta ni pedido de decisión. **Esta regla prevalece sobre cualquier otra formulación anterior de escalada en el corpus de skills; donde otro texto diga otra cosa, manda esta.**

## Procedimiento

1. **Prueba el bloqueo contra la evidencia.** Error real leído en la fuente (mensaje del proveedor, página, artefacto), no impresión ni resumen de otro agente. Sin bloqueo probado no hay búsqueda: se sigue ejecutando.
2. **Genera al menos dos alternativas reales.** Cada una con su costo, su riesgo y su efecto sobre el listón de la tarea. Una alternativa que baja el listón o salta una compuerta no es alternativa: se descarta al formularla.
2-bis. **COMPUERTA DE PAQUETES (2026-12-04, estándar firmado del board de prompts):** todo encargo a otra IA desde esta skill pasa antes por ~/workspace/contexto-completo-prompts/validar_paquete.py; sin paquete válido, no hay despacho. El estándar íntegro vive SOLO en su sede única, la skill contexto_completo_prompts: esta línea es puntero y regla breve, no el texto. **DUPLICACIÓN_AUTORIZADA_MOTIVADA (L-10, 2026-12-04): autorizada solo para esta cita corta; el bloque completo vive únicamente en su sede, la skill `contexto_completo_prompts`.**
3. **Audita la resolución antes de adoptarla.** Otra IA del panel — la de la fortaleza para ese dominio, por la doctrina del Team IA — revisa la solución candidata y dictamina: **IDÓNEA · IDÓNEA CON AJUSTES · NO IDÓNEA**, con motivos citados. Si dictamina no idónea, se vuelve al paso 2 con el motivo incorporado; tope de tres rondas de alternativa-auditoría, como en `arbitro_universal`. Las pruebas reversibles necesarias para evaluar una alternativa son parte de la evaluación, no su adopción.
4. **Adopta la idónea y verifica en el artefacto.** La solución se da por buena cuando el bloqueo desapareció en la realidad y la tarea completó — no cuando la auditoría la aprobó en papel.
5. **Escala a Sergio solo bajo la REGLA ÚNICA DE ESCALADA, y con soluciones.** Antes de consultar a Sergio, el problema pasa por el board completo (definición de `propagacion_actualizaciones_skills`: todas las IAs del panel): si alguna puede resolverlo, se resuelve ahí y Sergio no entra. Y aun con el board agotado, la consulta solo procede si el caso calza además en la lista cerrada del protocolo de resolución (ver la REGLA ÚNICA DE ESCALADA al inicio de esta skill); fuera de la lista, queda EN CONSULTA con las soluciones evaluadas como estado. Cuando la consulta sí procede, lleva: el bloqueo probado, cada solución intentada o auditada con su motivo de descarte, y las opciones que quedan con su costo y riesgo. Prohibido escalar un problema sin soluciones posibles, y prohibido escalar lo que el board no ha intentado.
6. **Asienta lo aprendido — de solución probada a mejora sentada (órdenes de Sergio, 2026-11-30).** Confirmada la solución en el artefacto (paso 4): (a) se redacta el BORRADOR del afinamiento de la skill dueña del frente; (b) el cambio se consulta al board y se audita (paso 3); (c) auditado, se agrega a la skill como regla o precedente fechado — recién ahí la mejora queda sentada y la ruta pasa a ser la por defecto. Todo texto que entra a una skill entra optimizado y comprimido (rige `compresion_de_instrucciones`). Sin el ciclo completo, la solución es un arreglo suelto, no una mejora. En paralelo: canonización por `procedimiento_probado_primero` y, si el bloqueo nació de una falla de una IA, `solucion_permanente_fallas_ia`.

## Precedente fundacional — Buffer, 2026-11-29 (verificado)

El precedente íntegro (relleno de credenciales que resolvía a la cuenta equivocada; ~35 minutos y cinco ingresos quemados sin auditar la resolución) vive en su sede única: `procedimiento_probado_primero` §Precedente fundacional. La lección que funda esta skill: no basta buscar alternativas — hay que **auditarlas antes de quemar los intentos** (paso 3).

## Precedente — el paquete no partido (2026-11-30, verificado)

La corrida de distribución del paquete de upgrades cerró los 6 canales como pendientes ante la marca de seguridad sobre el texto completo, sin generar la alternativa obvia — partir el relevo por skills — que la noche anterior había funcionado en ese mismo frente. Doble falla contra esta skill: no se generó la alternativa (paso 2) ni se consultó al board (paso 3); el problema llegó a Sergio sin soluciones (contra el paso 5). La corrección quedó canonizada en `propagacion_actualizaciones_skills` («Relevo bloqueado: se parte»).

## Límites

- No reemplaza al protocolo primario de terminar toda tarea (es su procedimiento), ni a `arbitro_universal` (juzga entregables; esta audita rutas de solución), ni a `provider_quota_contingency_ladder` (sus peldaños ya son las alternativas auditadas para cuota: ahí la búsqueda empieza en la escalera).
- La auditoría no es una excusa para dejar la tarea parada: corre en paralelo a la preparación de las alternativas y con el sentido de urgencia de siempre. Lo que no puede pasar es adoptar sin auditar, ni escalar sin soluciones.
- Sergio no entra al flujo de búsqueda: entra solo bajo la REGLA ÚNICA DE ESCALADA asentada al inicio de esta skill — board agotado **y** caso dentro de la lista cerrada, o gesto físico suyo — y con las soluciones sobre la mesa.
