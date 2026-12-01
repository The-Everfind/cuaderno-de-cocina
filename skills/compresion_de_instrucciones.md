# Compresión de instrucciones — el menor texto que opera igual

Cada vez que se crea o se actualiza una skill, un procedimiento o un protocolo, se revisan los textos afectados y se comprimen: la instrucción queda con el menor texto posible, escrito de forma lógica y estructurada, usando menos tokens y menos memoria SIN perder operatividad — p. ej. «esta regla quedó larguísima, comprímela» o «aplica la compresión a esta actualización». NO usar para resumir entregables para Sergio (rigen sus formatos de entrega) ni para acortar textos que él debe leer o aprobar.

## La regla (orden de Sergio, 2026-11-29)

Toda actualización dispara una pasada de compresión sobre los textos que toca: se elimina lo que no cambia ninguna conducta — duplicados, narración donde basta la norma, ejemplos que repiten la regla, versiones superadas — y lo que queda se reescribe en su forma más corta que siga operando igual. Comprimir es cambiar la forma, nunca la sustancia: si una frase sostiene una decisión, un límite o una compuerta, se queda.

## Procedimiento

1. **Delimita el radio.** Los textos del cambio y sus vecinos directos (la skill tocada, la sección que la cita, el protocolo que la repite). La búsqueda de redundancias es por contenido, no por memoria.
2. **Clasifica cada bloque.** Norma (manda una conducta) · dato (cifra, fecha, límite) · precedente (fundamenta la norma) · narración (cuenta sin mandar). Solo la narración y el duplicado salen; norma, dato y precedente se quedan, en su forma más corta.
3. **Reescribe en forma mínima operativa.** Una idea por línea; la estructura lógica primero (regla → pasos → límites); fuera muletillas y repeticiones de la misma orden en dos voces. Las órdenes textuales de Sergio que fijan una regla quedan VERBATIM: no se parafrasean al comprimir.
4. **Verifica la operatividad, no el tamaño.** La versión comprimida se contrasta contra la anterior: cada conducta que la vieja mandaba tiene su línea en la nueva (lista de ida y vuelta). Si una conducta se perdió, la compresión falló: se restaura esa línea. La medida del éxito no es «más corto» sino «igual de operativo, más corto».
5. **Aplica el reemplazo en su sitio.** La versión comprimida sustituye a la anterior en el mismo archivo (regla de reemplazo); la superada va al archivo frío solo si su historia aporta. La propagación del cambio corre por `propagacion_actualizaciones_skills`.

## Protección de líneas normativas (ajuste 15, 2026-11-29; defecto invertido el 2026-11-29) — compresión reactivada

- **La compresión automática sobre skills está REACTIVADA el 2026-11-29 por orden de Sergio** («Aplica el script» · «y luego la compresión»). Estuvo SUSPENDIDA por su decisión del mismo día («Primero el script y después reactivas lo de la compresión») hasta cumplirse la condición de reactivación: el script dio 7 de 7 en la regresión de la pasada del 2026-11-29, la auditoría del script quedó cerrada por Claude, el juicio de Gemini sobre las líneas de narración se hizo y las tres normas que encontró quedaron reubicadas en los cuerpos normativos de sus skills.
- **Defecto invertido — opción B (decisión de Sergio, 2026-11-29; recomendación de Claude en su auditoría del script):** la red de marcadores de la primera versión adivinaba qué línea era norma y dejó escapar una (6 de 7 en la regresión: el fragmento 18, «este núcleo se copia íntegro…»). Ya no se adivina: **toda línea de un archivo de skill o de mecanismo está protegida byte por byte por defecto**, y la compresión solo puede tocar las líneas que viven dentro de una sección declarada como NARRACIÓN por la lista cerrada de este ajuste. Cualquier cambio fuera de esas secciones rechaza la pasada entera — la protección no depende de la clasificación del agente.
- **Lista cerrada de encabezados de narración** (derivada del corpus vigente el 2026-11-29): «Precedentes» · «Precedentes fundacionales» · «Precedente fundacional». «Nota de diseño» fue retirada de la lista el 2026-11-29 (decisión de Sergio del 2026-11-29, recomendación de Claude en su auditoría de cierre: cero ocurrencias en el corpus y las notas de diseño pueden llevar normas). Un encabezado es de narración si su título normalizado es uno de esos o empieza con uno de ellos seguido de separador (—, –, -, (, : o ·). La línea del encabezado mismo siempre está protegida: declarar o des-declarar una sección es un acto normativo. Todo encabezado no listado, ambiguo o nuevo = sección protegida; ampliar la lista exige enmienda de esta skill con orden de Sergio.
- **Cambios autorizados:** el mecanismo `--autorizados` del script exime líneas concretas, y cada entrada exige procedencia — orden de Sergio con fecha o veredicto de un juez distinto de Jarvis (hallazgo de la auditoría de Claude, 2026-11-29: sin procedencia, el archivo de autorizados es la puerta por donde el productor se exime a sí mismo). Una entrada sin procedencia invalida el archivo entero.
- **Prueba de reactivación (registro histórico):** Se reactiva cuando proteger_lineas_normativas.py da 7 de 7 en la regresión de la pasada del 2026-11-29. — Condición cumplida el 2026-11-29 (regresión 7 de 7 verificada; auditoría de Claude cerrada; juicio de Gemini hecho y normas reubicadas).
- La clasificación de cada pasada (norma/dato/precedente/narración por bloque) queda registrada para la auditoría de los lunes.

## Precedentes

- **Optimízate, 2026-11-27 (verificado):** la consolidación fusionó duplicados en su fuente única y dejó 413 reglas únicas con pérdida cero — compresión como pasada de sistema, no de pieza.
- **El asiento compacto (2026-11-29):** `procedimiento_probado_primero` ya exigía registrar lo que funciona como lista compacta verificable, no narración; esta skill lo extiende a todo texto de instrucción.
- **Redundancia por diseño (2026-11-27):** los protocolos primarios viven duplicados en MEMORY.md y SOUL.md porque el runtime inyecta ambos por separado.

## Límites

- **Redundancia por diseño NO se comprime:** los protocolos primarios viven duplicados en MEMORY.md y SOUL.md porque el runtime inyecta ambos por separado — esa duplicación NO se comprime: sostiene la operatividad en dos superficies independientes. Comprimir sin mirar quién consume cada copia rompe el sistema.
- No reemplaza a `token_efficient_flow` (elige la ruta más barata para ejecutar una tarea) ni a `memory_management` (una sola casa por hecho): esta skill gobierna la FORMA de los textos de instrucción al actualizarlos.
- No gobierna la autoría de skills nuevas: escribir una skill desde cero lo rige `escritura_de_skills`; esta skill es su pasada de compresión sobre lo existente.
- Ninguna compresión baja un listón, borra un precedente fundacional ni suaviza una prohibición: si el texto corto ya no prohíbe lo que el largo prohibía, no es compresión, es pérdida.
- Los textos para lectura de Sergio (documentos, propuestas, traducciones) no se comprimen por esta skill: rigen sus formatos de entrega.
