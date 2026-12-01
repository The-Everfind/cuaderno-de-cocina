# Regresión y promoción de controles — ningún control vale más de lo que probó

Mantiene los casos de prueba de regresión de los CONTROLES de la casa, construidos con los artefactos reales de cada falla — la foto de la pieza 265, el titular de la 266, la copia con «41 criterios», el diff de la compresión del 2026-11-29 — y aplica la regla de promoción: un control sube de tipo solo cuando corrió con resultado registrado y atrapó en prueba el artefacto real de su falla — p. ej. «¿ese control ya probó que atrapa su falla?» o al dar por cerrado un control nuevo. NO usar para el set dorado de regresión de prompts (rige `~/workspace/mecanismo-aplicacion/set-dorado-regresion-v1.md`) ni para juzgar entregables (rige `arbitro_universal`): esta skill prueba controles, no piezas ni prompts.

## La regla (regla de promoción de `compuerta_de_skills`, arbitraje del board adoptado por Sergio el 2026-11-29)

**Un control sube de tipo solo cuando corrió con resultado registrado y atrapó en prueba el artefacto real de su falla. Un diseño sin probar no cuenta como control.** Las pruebas anunciadas miden capacidad demostrada; solo la prueba ciega sobre el artefacto real acredita control. (Procedencia según el ajuste 17: propuesta del arbitraje, ratificada por la adopción de Sergio.)

## Casos semilla (artefacto real → control que debe atraparlo)

1. **Foto original de la pieza 265** (entorno cerrado) → la auditoría de visión vigente y la cola verificada: debe marcar NO APTO según el criterio de foto vigente.
2. **Titular original de la pieza 266** → LA LLAVE (lectura en frío del titular): debe dar NO PASA sin leer el texto.
3. **Una copia documental con «41 criterios»** → la búsqueda de desincronización de `integridad_normativa`: debe encontrarla y reportarla.
4. **El diff real de la compresión del 2026-11-29** → el script de protección de líneas normativas: debe rechazar la pasada; si lo atrapa, la prueba de regresión de la falla 16 queda hecha.

## Pasos

1. **Alta de caso**: cada falla nueva con artefacto real entra como caso — artefacto, control que debe atraparlo, resultado esperado, fecha. Sin artefacto real no hay caso: no se inventan ejemplos.
2. **Pruebas anunciadas (10–15)**: la batería declarada se corre a la vista; su resultado se registra como «capacidad demostrada», nunca como control probado.
3. **Pruebas ciegas de conducta (1–9)**: se insertan en encargos reales sin aviso al productor; solo estas acreditan que un control de conducta opera. Si una prueba no fue ciega, se registra como capacidad, no como control.
4. **Promoción**: con la corrida registrada que atrapó el artefacto real, el control sube de tipo en la tabla de `compuerta_de_skills` (disciplina → script → gancho/cron → estructural) y el cambio queda asentado en el registro de fallas con fecha y evidencia.
5. **Consumo semanal**: los resultados alimentan la métrica de la auditoría de los lunes; un control que falla su caso de regresión baja de tipo en el mismo acto y la falla vuelve a abrirse.

## Estado del mecanismo

Norma vigente desde el 2026-11-29. **Estado real (cierre verificado el 2026-11-29, supersede a la redacción «solo diseño» para el caso del script):** el caso 4 — el script de protección de líneas normativas contra el diff real de la compresión del 2026-11-29 — **corrió y atrapó: regresión 7/7, script v2 aprobado (opción B) con auditoría de Claude cerrada**, y la **compresión quedó reactivada solo sobre narración**. Ese control queda probado en esa medida; el resto de la batería de casos y el protocolo de inserción ciega siguen según su corrida registrada, sin promoverse por declaración.

## Límites

- No crea controles ni los construye: los prueba y certifica su tipo; la construcción es de la fase y la skill dueñas.
- No duplica el set dorado de prompts: aquel verifica cambios de prompt; esta verifica que un control atrape la falla que dice cubrir.
- No sustituye el juicio de un entregable: un caso de regresión prueba el control, no publica ni bloquea piezas reales — las piezas de los casos corren en entorno cerrado o como inserción ciega ya autorizada por esta regla.
