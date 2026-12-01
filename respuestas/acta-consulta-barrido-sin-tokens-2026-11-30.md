# Acta — Consulta al board: evaluación del barrido sin tokens

**Fecha:** 2026-11-30 (noche, PT) · **Expediente:** expedientes/consulta-programa-sync-sin-ia-2026-11-30.md · **Adenda rectora:** expedientes/adenda-evaluacion-barrido-sin-tokens-2026-11-30.md · **Anexo (referencia):** expedientes/anexo-codigo-programa-sync-final-2026-11-30.md
**Objeto evaluado:** el funcionamiento del sistema (gatillo, dinámica, ingreso en el flujo, costo en recursos del anfitrión), no el código línea por línea.

## Veredictos por miembro

| Miembro | Vía | Veredicto | Confianza |
|---|---|---|---|
| Qwen | URL del repo, prueba de lectura exacta | APRUEBO CON CAMBIOS | 85 |
| Gemini | URL del repo, prueba de lectura exacta | APRUEBO CON CAMBIOS | 82 |
| ChatGPT | URL del repo, prueba de lectura exacta | APRUEBO CON CAMBIOS | 80 |
| DeepSeek | URL del repo, prueba de lectura exacta | APRUEBO CON CAMBIOS | 80 |
| Perplexity | Texto pegado (su excepción aprobada; cifras tomadas como dadas, declarado por ella) | APRUEBO CON CAMBIOS | 78 |

**Resultado de la ronda: APROBADO CON CAMBIOS, por unanimidad (5/5). Sin rechazos.** Claude no votó (ventana de uso agotada; su adhesión podrá ir como anexo sin reabrir el veredicto, por la regla de reemplazo).

## Condiciones convergentes (las piden 3 o más miembros; son requisito antes de apagar el cron de agente de respaldo)

1. **Gatillo:** se mantiene el temporizador fijo cada 5 minutos. No se adopta disparador por evento por ahora (exigiría un vigilante residente, con riesgo de eventos perdidos y de archivos a medio escribir). Se revisa solo si algún día se exige latencia menor de 5 minutos.
2. **Vigilancia de frescura (latido):** control automático de la antigüedad del archivo de estado del programa; si supera el umbral (propuestas entre 15 min y 1 h), levanta excepción, despierta a un agente y se repone con el instalador.
3. **Recuperación ante sustitución de la VM:** instalador idempotente de una sola orden, probado con un simulacro de borrado y reinstalación del temporizador; la reposición queda escrita en la lista de puesta en marcha de una VM nueva; las unidades del temporizador se versionan junto al programa.
4. **Apagado del respaldo con fecha y condición:** el cron de agente cada 4 h se mantiene hasta que la vigilancia de frescura y el simulacro de reposición pasen; entonces se deshabilita (la definición se conserva) y se define qué lo reactivaría.
5. **Regla de la casa para programas del anfitrión (criterio de Sergio, aprobada por el board):** se fija AHORA, antes de que se acumulen programas. Contenido convergente: prohibido todo programa residente sin aprobación expresa del board; diseño por defecto despertar–revisar–morir; frecuencia no mayor que cada 5 minutos para programas que tocan red, salvo justificación; techo de huella por corrida (del orden de 1 segundo de procesador en vacío; Perplexity agrega menos de 200 MB de memoria pico); obligatorio: candado, archivo de estado, log con rotación, responsable nombrado y registro único de programas con gatillo, frecuencia y huella medida; revisión periódica del total acumulado. El barrido sin tokens queda como primer inscrito y conforme (72 ms por corrida en vacío, cero memoria entre corridas).
6. **Compuerta de saneado:** la lista de patrones se mantiene como lista viva, con revisión periódica y responsable; se reconoce por escrito que es una lista cerrada de patrones conocidos, no una garantía contra todo secreto nuevo, codificado o parafraseado.
7. **Bandera de excepción gobernada:** se define quién la vigila y con qué plazo de atención; la nota de excepción nombra el archivo o archivos retenidos, no solo el tipo de excepción.

## Propuestas individuales (un solo miembro; quedan registradas, no son condición)

- Perplexity: Persistent=true en el temporizador (recuperar corridas perdidas tras un apagado); candado tipo flock; escritura atómica (temporal + renombrar) o espera de estabilidad al depositar en la cola; pausa (cooldown) guardada en el estado tras un límite de tasa; procesar la cola por orden de llegada y no por orden de directorio; antigüedad máxima de una bandera sin atender antes de avisar.
- Gemini: presupuesto diario de procesador por programa dentro de la regla de la casa.
- ChatGPT: contar el costo del respaldo mientras viva (6 corridas en vacío al día ≈ 288 mil tokens) al fijar su fecha de apagado.

## Posdata — La pregunta 1 la resolvió el dueño la misma noche (22:18 PT)

Tras cerrarse esta ronda, Sergio decidió la pregunta 1 por su cuenta: **se queda el reloj de 5 minutos como red de fondo Y se suma el gatillo por evento**. Ya implementado y probado en vivo a las 22:18 PT: quien encola toca el archivo `cola-repo/.disparar`, una unidad path de systemd lo detecta y arranca el barrido en el acto (en la prueba, la corrida partió el mismo segundo del toque y la sonda quedó subida y verificada en 20 segundos). El programa consume el gatillo al abrir la corrida y nunca lo incluye en el lote; no hay procesos residentes nuevos (la espera la hace systemd). Documentado en el README del programa.

Efecto sobre esta acta: la condición convergente 1 queda sustituida por la decisión del dueño — el esquema final es reloj como piso + evento que adelanta la corrida, que coincide con la propuesta individual que Perplexity dejó registrada en esta misma ronda. Todo lo demás (veredicto, condiciones 2 a 7 y la regla de la casa) queda igual.

## Hecho verificado la misma noche (responde a la prueba que pide Perplexity)

La compuerta ya retuvo en vivo dos archivos antes de esta evaluación: una sonda de excepción deliberada (22:06 PT) y el propio expediente de esta consulta (22:10 PT, por un literal de la familia de patrones de red local dentro de su anexo de código); corregido el literal por el frente dueño, el programa lo subió y verificó a las 22:16 PT, llevado por el propio barrido sin tokens.
