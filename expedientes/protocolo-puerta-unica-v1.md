# Protocolo de puerta única — v1

**Fecha:** 2026-12-04 · **Rector:** `arquitectura-enrutamiento-hibrido-v2-destilada.md` · **Skill operativa:** `enrutamiento_hibrido`
La puerta única es el punto por donde toda delegación externa de la casa pasa — como reglas y validadores, no como un agente en serie.

## Artículos

1. **Ninguna ruta sin matriz.** Toda delegación a una IA externa o conector pasa por la matriz viva del gestor: función asignada, salud verificada con fecha y cuota. Una ruta sin verificación en vivo fechada no es una ruta.
2. **La puerta no es una persona.** La ejecutan los validadores deterministas (`arbitro.py`, `enjambre.py`, `vigia.py`) y el `enrutador.py`, ejecutor de la lógica de ruteo, y Jarvis solo en los encargos que él despacha. Los trabajos programados nacen autónomos desde la plantilla; ningún cron espera a un agente.
3. **Exención trivial.** Petición de un paso, con cierre inmediato, sin espera externa ni segundo agente: ejecución directa. La puerta no frena lo que el protocolo de full velocidad manda acelerar.
4. **Lo mecánico no paga tokens.** Antes de asignar asiento, la parte mecánica va a la capa de scripts. Si una tarea llega a una IA y resulta mecánica, se devuelve a scripts y la IA queda libre.
5. **El paquete viaja completo.** Todo encargo a otra IA sale con las 10 piezas de `contexto_completo_prompts` en un solo envío consolidado, con acuse verificado. Nada de goteo.
6. **Datos: la compuerta es de ruteo.** El saneamiento se decide EN la puerta (elegibilidad), no después: salud, finanzas, estatus migratorio, direcciones, teléfonos, identificadores y credenciales nunca salen; todo tier gratuito se trata como superficie pública. La elegibilidad incluye además la modalidad: todo plan gratuito es SOLO TEXTO, con la excepción de Gemini por web (fotos y PDFs; por API sigue en texto).
7. **Presupuesto único declarado.** Una corrida = un presupuesto: presupuesto único declarado antes de ejecutar y contrastado contra la cuota viva verificada en la matriz; la puerta declara y contrasta — no reserva ni descuenta cuota. Sin presupuesto no hay despacho. Si la tarea se parte (Enjambre), ese presupuesto es el **techo de la corrida** y se **reparte por unidad** en el manifiesto; no hay segunda declaración de corrida, y la de cada unidad — que `enjambre.py` exige — no se exime.
8. **Freno compartido.** Ante 429, CAPTCHA o límite: se detiene esa ruta y se releva por la escalera declarada. El estado del freno es del sistema entero. Jamás reintentos en caliente.
9. **Fallo total con estado.** Si no hay relevo válido (nivel mínimo y familia del árbitro son intocables): dentro del ámbito de `provider_quota_contingency_ladder` (flujos de publicación y todo rol del board) manda su escalera — buscar otra forma viva → reemplazar al 100 % → si no es reemplazable, excluir y cerrar sin la función; nada queda estacionado a la espera de que un proveedor se libere, y solo el fallo de los tres niveles de un rol escala a Sergio. Fuera de ese ámbito, y solo con bloqueo externo verificado y nombrado, la petición se difiere con causa y hora de reintento, y lo urgente se reporta a Sergio como estado en el mismo acto — no como pedido de aprobación, salvo los casos cerrados de `protocolo_resolucion_contingencia`. La puerta nunca devuelve silencio.
10. **Cierre con reconciliación.** Toda corrida cierra con su registro (ruta, modelo, skill, resultado, tokens reales si el proveedor los da) y su línea de costo: real vs presupuesto, o «sin medir». Un cierre sin registro no es un cierre.
11. **Costo $0.** Ninguna ruta de la puerta cuesta dinero: si un proveedor pide pago, esa ruta se declara caída y se releva. Pagar exige orden expresa de Sergio, fuera de este protocolo.
12. **La puerta se audita.** Este protocolo y sus piezas (flujo, skill, script) se evalúan por agentes independientes y un juez antes de darse por vigentes, y su revisión se ancla a la auditoría semanal de IAs de los lunes, que ya consume la matriz del gestor como insumo único del panel.

## Lo que la puerta NO es

- No es un permiso que se pide: es el camino por el que el trabajo pasa.
- No sustituye las compuertas de las skills rectoras (arbitraje, publicación, distribución): las encadena.
- No decide el contenido de ningún encargo: decide la ruta, el presupuesto y la evidencia.
