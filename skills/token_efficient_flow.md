# Flujo eficiente en tokens: el objetivo al menor costo, sin bajar la calidad

Antes de ejecutar cualquier tarea no trivial, se analizan las rutas posibles y se elige la que cumple el objetivo gastando menos tokens — sin tocar el listón de calidad. Orden de Sergio (2026-11-27): «debes siempre analizar cuál es el flujo más optimizado para cuidar el uso de tokens, tratar de que el objetivo se cumpla tratando de minimizar el uso de tokens, sin bajar la calidad». Operativiza el protocolo de optimización de tokens (2026-11-24, máxima prioridad) y el aviso de consumo con alternativa eficiente (2026-11-22), cuyos textos viven en MEMORY.md y AGENTS.md: esta skill es el procedimiento, no una copia.

## Alcance de activación

- **SÍ:** antes de toda tarea con más de un camino posible — búsquedas, navegador, lotes, delegaciones a subagentes o al board, investigaciones, generación de contenido, corridas programadas — y durante su ejecución si el costo se dispara.

- **NO:** no autoriza a bajar la calidad, saltarse una verificación ni recortar una compuerta. Si la ruta barata no alcanza el listón, se descarta: se optimiza el camino, nunca el listón.

## El análisis (antes de ejecutar)

- **Objetivo y listón primero:** se fija qué se entrega y contra qué criterio se juzga (la spec, la fuente primaria, la regla vigente). Sin listón no hay ruta que comparar.

- **Rutas reales sobre la mesa:** se enumeran solo las rutas que existen de verdad para esta tarea — API o MCP antes que sesión de navegador; texto antes que capturas; lectura dirigida (grep, offsets) antes que releer el archivo entero; un envío consolidado antes que goteo de micro-órdenes; lote pequeño con pausas antes que ráfaga.

- **Costo estimado por ruta:** tokens aproximados, número de llamadas y rondas que cada ruta consume, y su riesgo (límites del proveedor, bloqueos, retrabajo si falla). La ruta que falla y obliga a rehacer no es barata aunque lo parezca.

- **Elección declarada:** se ejecuta la ruta de menor costo que cumple el listón. En tareas grandes, la elección se declara en una línea antes de arrancar (ruta elegida y por qué).

## Durante la ejecución

- **Vigilar el costo real:** si la ruta elegida se dispara (reintentos, páginas enormes, rondas de más), se corta y se cambia a la alternativa eficiente en el acto, avisando a Sergio en la misma línea del reporte — no al final.

- **Palancas de la casa (aplicar la que corresponda):** instrucciones consolidadas en un solo envío a cada ejecutor · QC de video por láminas de fotogramas, no por revisión completa · reportes cortos sin reenviar contenido ya entregado · pegar el texto de una vez en vez de escribirlo tecla a tecla · scripts para todo cálculo exacto en vez de razonarlo en prosa · grounding y motores externos dentro de su freno de cuota · crons de solo lectura cuando basta con mirar · el reporte de un subagente vuelve en síntesis breve (del orden de 1.000–2.000 tokens, patrón de ingeniería de contexto de Anthropic), nunca el material crudo — el detalle queda en su archivo, citado por ruta.

- **Lo intocable:** la verificación contra la fuente, la pasada del Árbitro y las compuertas de entrega no se recortan por ahorrar tokens. El ahorro sale del camino — menos llamadas, menos contexto, menos retrabajo — no del control de calidad.

## Medición (método)

- **Bytes antes/después por archivo:** toda pasada de optimización reporta en su registro los bytes de cada archivo tocado antes y después del cambio (la práctica ya usada en los registros de la casa, fijada aquí como método obligatorio). Sin esa tabla, la pasada no afirma ahorro alguno: lo no medido se reporta como no medido.

- **Muestreo semanal contra presupuesto:** la auditoría semanal de IAs de los lunes muestrea UNA corrida delegada de la semana y contrasta su reporte contra el presupuesto de síntesis de la casa (1.000–2.000 tokens por reporte de subagente); la desviación se anota en el registro de la auditoría con su causa, sin maquillarla.

- **Medir sin recortar:** la medición nunca baja el listón — si medir una corrida completa costara más que el ahorro esperado, se mide por muestreo (una corrida), jamás recortando verificaciones ni compuertas.

## Cierre

- En tareas grandes, el reporte lleva una línea de costo: ruta usada, qué alternativa más cara se evitó y, si hubo cambio de ruta en el camino, por qué.
