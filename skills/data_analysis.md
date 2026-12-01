# Análisis de datos: cifras con script y verificación contra la fuente

La manipulación de Excel/CSV y las visualizaciones viven en la skill de sistema `documents` (y la conciliación contable en `business-finance`); esta skill agrega la síntesis de la casa: ningún cálculo a pulso y ninguna cifra sin verificar contra su fuente. No reimprime las guías de formato del sistema.

## Alcance de activación

- **SÍ:** cuando el encargo pida analizar datos — Excel, CSV, estadísticas, cálculos, tendencias o visualizaciones — o cuando una cifra calculada vaya a sustentar una decisión o una entrega. **NO:** para leer un solo dato puntual del registro (eso lo rige `check_current_record_before_asserting`) ni para la producción del documento final, que corre por `documents` y su compuerta `deliverable_spec_gate`.

## Procedimiento

- **La fuente manda:** se trabaja sobre el archivo o registro original; si hay varias versiones, se identifica la vigente antes de calcular (regla de reemplazo: la más reciente manda) y se declara cuál se usó.
- **Todo cálculo por script:** sumas, promedios, porcentajes, tendencias y conversiones se calculan con script o con las fórmulas de la propia hoja — nunca aritmética de cabeza ni «a ojo»; el script queda guardado con el trabajo para poder repetirlo (precedente de la casa: los scripts de `job_vacancy_hard_filter` y `social_publishing_standing_authorization`).
- **Verificación de ida y vuelta:** los totales calculados se cotejan contra un total independiente de la fuente (suma de control, conteo de filas, cifra publicada); una discrepancia se reporta con su causa, no se promedia ni se esconde.
- **Puertas antes que puntaje (en comparaciones para decidir):** primero los requisitos de elegibilidad que descalifican (filtros duros); la puntuación ponderada se aplica solo entre los elegibles. Prueba de sensibilidad: si mover levemente los pesos invierte al ganador, se reporta la inversión en vez de entregar un ganador de precisión falsa. (Formato destilado de «Smarter with AI — 12 Claude Cheat Sheets», pág. 2, aplicado por orden de Sergio, 2026-11-29.)
- **Supuestos a la vista:** toda tasa, tramo o constante usada en un cálculo se imprime con su base (ley, tabla oficial, dato del registro); lo que no conste se etiqueta como estimación pendiente de confirmación, nunca como dato.
- **Presentación:** la cifra sale con su unidad, su período y su fuente en la misma línea; tendencias y visualizaciones solo cuando aportan a la decisión, construidas sobre los datos ya verificados. Cada cálculo entregado queda trazable: script, fuente y fecha citados.
