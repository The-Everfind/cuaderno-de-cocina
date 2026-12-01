# Consulta al board — Flujo de búsqueda según Google Trends para las dos revistas (2026-12-01)

Orden de Sergio (2026-12-01, en llamada): revisar cómo sacarle el mayor provecho a Google Trends en las DOS revistas (The Buyer's Pulse y Auto Buyer's Pulse) y armar un flujo de búsqueda de acuerdo a tendencias: publicar información que la gente ya está buscando y quiere leer, atractiva para leer. Se pide el dictamen del board sobre el borrador de abajo antes de cablearlo. Sergio no entra en el flujo: solo si ninguna IA puede resolverlo se le escala, con las soluciones evaluadas.

FRASE-VERIFICACION: «La señal no manda: Trends pondera entre verificadas, nunca sustituye la verificación ni la línea editorial.»

## Hechos verificados hoy (no re-discutir)

- Google Trends web funciona directo y gratis: «Trending Now» por país y categoría (Tecnología = cat. 20), actualización ~cada 10 min, con volúmenes; «Explorar» compara temas y muestra consultas en alza (rising queries). Verificado en vivo el 2026-12-01 09:56 PT.
- La API oficial de Trends sigue en alfa cerrada por solicitud: NO es ruta disponible. La ruta directa hoy es la web.
- BuzzSumo (más compartidos por rubro) cuesta desde $199/mes: fuera por la regla de cero pagos nuevos, salvo orden expresa.
- Mapa de fuentes ya creado: mecanismo-aplicacion/mapa-fuentes-tendencias.md (interno de la casa).
- Flujo vigente que NO se rompe: prompt de búsqueda v3 (fórmula literal + doble pasada + RSS/panel + ranking §3 nombre conocido + cifra/conflicto), compuertas de titular CLIC/REENVÍO y de foto, esquema de zonas con 12 momentos PT. Trends entraría como SEÑAL adicional, no como reemplazo.

## Borrador de flujo a dictaminar (v1)

1. **Señal por pasada:** en cada caza (02:00 · 05:30 · 10:00 · 15:30 PT), leer Trending Now filtrado por las geografías de las zonas de la revista (ES · PT/BR · PE · MX · US) y las categorías de cada revista (Tecnología para TBP; Autos/transporte para ABP). Registrar los temas en alza con su volumen y hora de lectura.
2. **Cruce:** tema en alza ∩ línea editorial ∩ verificación contra fuente primaria = candidata con «demanda verificada». La señal de Trends pondera el ranking §3 (desempate entre candidatas verificadas), nunca sustituye la verificación ni mete un tema fuera de línea.
3. **Titular con la consulta real:** las «rising queries» de Trends dan las palabras exactas que la gente busca; se usan como insumo del titular (la compuerta CLIC/REENVÍO y la línea ética siguen mandando; prohibido clickbait).
4. **Momento:** si la curva del tema está subiendo y hay pieza verificada, se prioriza su slot; si la curva ya cayó, la pieza pierde prioridad frente a otra con demanda viva.
5. **Medición:** la bandeja registra por pieza si nació con señal Trends (tema, volumen, hora). Revisión semanal: rendimiento (impresiones/engagement de LinkedIn) de piezas con señal vs. sin señal; el flujo se queda solo si la señal demuestra ventaja.
6. **ABP:** mismo esquema con su categoría y sus modelos/lanzamientos; las consultas en alza por modelo alimentan su caza.

## Lo que se pide a cada IA

Dictamen sobre el borrador v1: **PASA · PASA CON AJUSTES · NO PASA**, respondiendo con precisión:

- **(a)** ¿La señal de Trends suma sin degradar el flujo v3? ¿Dónde exactamente se gana y dónde se puede perder?
- **(b)** Riesgos: Trends mide búsqueda, no lectura; picos efímeros o de ruido (deportes, celebridades) que contaminen la línea editorial; sesgos por país/idioma. ¿Cuáles son reales y cómo se acotan?
- **(c)** Umbral mínimo de señal: ¿qué exigencia concreta (volumen, persistencia de la curva, número de geografías, ventana de horas) debe cumplir una candidata para que la señal pese en el ranking §3? Propón cifras, no principios.
- **(d)** Medición sin autoengaño: ¿cómo se diseña la revisión semanal para que la comparación con-señal vs. sin-señal sea honesta (muestra mínima, variables de confusión, criterio de corte para quedarse o descartar el flujo)?

## Formato de respuesta (obligatorio)

1. Cita primero la FRASE-VERIFICACION, literal.
2. Dictamen: PASA · PASA CON AJUSTES (nombrando cada ajuste exacto) · NO PASA, con motivos.
3. Respuestas (a), (b), (c) y (d) — en (c) y (d), cifras y diseño concretos.
4. Cierra con tu confianza 0-100.
