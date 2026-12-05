# Buffer — ahorro de llamadas a la API

Disciplina de gasto de la API de Buffer: la cuota gratuita se reserva para publicar y verificar publicaciones; las lecturas se hacen solo cuando se necesitan y siempre de la forma más optimizada (en lote, una vez al día como máximo para estadísticas, sin relecturas). Usar SIEMPRE antes de cualquier llamada a la API de Buffer (publicar, verificar, sondear) en las tres cuentas — p. ej. «publica esta pieza por la API» o «verifica los permalinks del corte». NO usar para decidir qué hacer cuando la cuota ya se agotó (rige `provider_quota_contingency_ladder`) ni para optimizar tokens de conversación (rige `token_efficient_flow`).

## La regla (orden de Sergio, 2026-12-01)

«Tenemos que ahorrar ahí lecturas porque mil me parece que es un poco corto para lo que hacemos.» — La cuota de la API de Buffer se gasta solo en publicar y en verificar lo publicado; toda lectura evitable queda fuera de esa API.

## Datos (verificados)

- Plan Free de Buffer: **1.000 llamadas por canal cada 30 días**, compartidas entre lecturas y escrituras; sublímites de 150/15 min y 600/24 h. (Verificado 2026-11-06/07 y 2026-12-01.)
- Buffer refresca las métricas de LinkedIn **una vez al día** (ingesta ~21:10 PT): leer estadísticas por su API más de una vez al día devuelve la misma data. (Verificado 2026-11-07.)
- Las estadísticas NO salen de la API de Buffer desde el 2026-11-27: el Centro de Control lee LinkedIn directo (web / serie nativa de la página).
- Precedente: la cuota de la cuenta personal se consumió por lecturas de métricas y la API quedó en 429 de lectura y escritura (2026-11/12).

## Pasos

1. **Estadísticas: solo cuando se necesitan, y optimizadas.** La fuente regular de estadísticas es LinkedIn directo (regla del 2026-11-27). Si una lectura por la API de Buffer hace falta — por necesidad operativa o porque Sergio la pide — se hace **una sola vez al día por cuenta** (Buffer refresca 1 vez/día, ~21:10 PT: releer el mismo día devuelve la misma data), en una sola consulta en lote, y su resultado se reutiliza todo el día. Aclaración de Sergio (2026-12-01): «él también puede leer si es que lo necesita; solamente que de manera muy optimizada».
2. **Una llamada por publicación.** Crear el post con la foto adjunta en la misma mutación (así opera el Centinela v3); prohibidas las cadenas borrador → edición → publicación salvo causa registrada.
3. **Verificación en lote.** Una sola consulta `posts(first:N)` por corte devuelve los permalinks de todas las piezas del corte; nunca una consulta por post.
4. **IDs fijos, sin redescubrir.** Los IDs de organización y canal viven en el estado del Centinela; ninguna corrida los vuelve a consultar.
5. **Sondeo con tope.** `probe-api`: máximo 1 por corrida y por cuenta; los guardianes reutilizan el estado registrado por el Centinela en vez de volver a sondear.
6. **Sin polling.** Si un permalink aún no se expone, se registra pendiente y lo verifica la siguiente corrida programada; ningún bucle de reintentos.
7. **Conteo por corrida** (propuesta de Jarvis, 2026-12-01): cada corrida anota en el estado del Centinela las llamadas usadas por cuenta; si la proyección supera ~700 antes del día 20 de la ventana, el guardián lo reporta como titular.
8. **Ante 429: parar, no forzar.** Rige `provider_quota_contingency_ladder` (descenso a la ruta web ya probada) y el ritmo anti-límite de AGENTS.md.

## Límites

- No reemplaza a `provider_quota_contingency_ladder` (la contingencia cuando la cuota se agota) ni a `token_efficient_flow` (tokens, no llamadas).
- Leer cuando se necesita está permitido bajo esta disciplina; lo prohibido es la lectura automática, repetida o sin necesidad — y releer estadísticas el mismo día, que devuelve la misma data.
- No cambia rutas de publicación ni compuertas de calidad: solo reduce cuántas llamadas hace cada corrida.
