# Referencia profesional primero — ningún encargo se produce sin referencia

Regla general de flujo (orden de Sergio, 2026-12-04): ante TODO encargo de Sergio, antes de producir cualquier pieza o ejecutar cualquier tarea con entregable, se revisan trabajos profesionales reales del mismo tipo y se toman como referencia de estructura, gramática y nivel. Sin referencia registrada, no se produce. «No me presentes cualquier cosa.»

## Por qué existe

Jarvis tendía a producir desde su propio criterio sin contrastar con el oficio real; el resultado salía por debajo del estándar profesional (precedente: el diagrama de arquitectura v1, 2026-12-04 — columna de flechas hacia abajo, fondo de cuadrícula vendido como «trama tecnológica»). La referencia externa es el piso de calidad: lo que los profesionales de ese tipo de pieza ya resolvieron.

## El flujo (obligatorio, en este orden)

1. **Identificar el tipo de pieza o tarea** (diagrama, informe, portada, plan, código, texto…).
2. **Buscar y revisar al menos 2 trabajos profesionales reales** de ese tipo (empresas serias, practicantes reconocidos, estándares del oficio — p. ej. ANSI/ISO 5807 para flujogramas).
3. **Registrar cada referencia** con el script: fuente (URL o nombre verificable) + qué se adopta de ella (estructura, gramática, nivel, decisiones concretas).
4. **Verificar la compuerta** con el script: sin registro válido, la producción no arranca (fail-closed).
5. **Producir sobre la referencia**: la pieza adopta la gramática de las referencias; las desviaciones se justifican por el caso concreto, no por gusto del ejecutor.
6. **Declarar en la entrega** qué referencias se usaron y qué se adoptó de cada una.

## El script

`~/workspace/referencia-profesional/referencia.py`

- `registrar --tarea <slug> --tipo <tipo> --fuente <url-o-nombre> --adoptado <qué se toma>` — asienta una referencia.
- `verificar --tarea <slug>` — exit 0 si la tarea tiene ≥2 referencias con fuente y adoptado; exit 1 y mensaje si falta (la producción se detiene).
- `listar --tarea <slug>` — muestra el registro de la tarea.
- Registro durable: `~/workspace/referencia-profesional/registro.json`.

## Cuando el encargo es un diagrama de flujo — lista completa (Sergio, 2026-12-04)

Todo diagrama de flujo que Sergio pida se construye con TODOS estos puntos, siempre, sin que tenga que repetirlos:

1. **Referencia profesional primero**: se revisan ejemplos reales de flujogramas profesionales y la simbología estándar (ANSI/ISO 5807) antes de dibujar; la gramática sale de ahí, no de la improvisación.
2. **Flujograma correcto, no una lista con flechitas hacia abajo**: ramas laterales reales en cada decisión, bucles de retorno dibujados como bucles (suben por el lateral y reingresan al punto correcto), caminos paralelos cuando el proceso es paralelo (con su convergencia), vigilancia como vía transversal conectada en ida y vuelta con lo que vigila, entradas y salidas marcadas.
3. **Ninguna rama negativa muere**: todo «no cumple / no / falla» pasa por determinar la causa con evidencia y regresa al punto que gobierna el ciclo (en el sistema de Jarvis: a los Diez Protocolos Primarios) o a su ruta de corrección/relevo/escalada, dibujada.
4. **Quién ejecuta y quién vigila, en cada parte**: cada caja o capa lleva su par de etiquetas «Ejecuta:» y «Vigila:» con el responsable real.
5. **Bien espaciado**: aire generoso y consistente entre capas, cajas y filas; márgenes internos amplios; ninguna etiqueta toca una flecha ni una caja; legible en escritorio y en móvil.
6. **Paquete visual de la casa** (regla permanente en MEMORY.md): paleta clara con degradado y varios degradados sutiles mezclando TODA la paleta, vidrio esmerilado, paneles flotantes, transparencias, difuminados, letras siempre en color sólido, fondo con trama tecnológica real (trazas de circuito con nodos — una cuadrícula NO es trama tecnológica) y con los empalmes del patrón calzados (continuidad envolvente, sin cortes en las uniones).

## Alcance

- Aplica a todo encargo con entregable o pieza, de cualquier tipo y canal. No aplica a respuestas conversacionales ni a consultas sin pieza.
- Es el paso previo dentro de la Puerta Única: la tarea se clasifica, pasa por esta compuerta de referencia y recién entonces va al gatillo de skills y al decisor.
- Quien vigila: el script (compuerta mecánica) y, en piezas arbitradas, el árbitro contrasta la pieza contra las referencias registradas.
