# Respuesta del board — ChatGPT — Consulta Google Trends 2026-12-01
Fuente: (URL de sesión de la plataforma, omitida por saneado)

### 1. Expediente principal

**FRASE-VERIFICACION:** «La señal no manda: Trends pondera entre verificadas, nunca sustituye la verificación ni la línea editorial.»

### Dictamen del flujo: **PASA CON AJUSTES**

**Motivos:** La arquitectura del flujo v1 es correcta en su jerarquía: la verificación y la línea editorial mandan; la señal solo pondera. Ese principio evita el riesgo principal, que sería publicar por moda. Por eso no es un NO PASA.

Pero el borrador, tal como está escrito, tiene tres debilidades operativas que lo harían frágil en la práctica:

1.  **El umbral es implícito:** no define cuándo la señal "pesa". Sin un umbral cuantitativo, cada pasada decidirá por intuición.
2.  **La medición no es ciega:** la revisión semanal comparará piezas que el equipo ya sabe que llevaban señal, con riesgo de sesgo de confirmación y de que las piezas con señal reciban mejor tratamiento (titular, foto, slot) que el grupo control.
3.  **ABP queda como apéndice:** el punto 6 dice "mismo esquema", pero ABP tiene otra cadencia de noticias (lanzamientos discretos, no flujo continuo) y otro volumen de búsqueda. Aplicar los mismos umbrales lo condenaría a no tener señal nunca.

**Ajustes exactos:**

1.  **Ajuste 1 — Umbral cuantitativo en (c):** una candidata solo recibe peso de señal si cumple: (i) volumen Trending Now ≥ 5.000 búsquedas en 24 h en al menos una geografía de la revista, o ≥ 1.000 si el tema es de nicho B2B (infraestructura, chips, almacenamiento) y aparece en ≥ 2 geografías; (ii) persistencia: la curva está en ascenso o meseta en al menos 2 lecturas consecutivas de Trending Now separadas ≥ 2 horas; (iii) rising queries con crecimiento ≥ +100% o etiqueta "Breakout" en las últimas 24 h.
2.  **Ajuste 2 — Tope de peso:** la señal nunca puede mover una pieza más de 1 posición en el ranking §3, ni desempatar a favor de una pieza cuya verificación sea más débil o más tardía que la competidora. El desempate por señal solo opera entre candidatas con el mismo nivel de verificación.
3.  **Ajuste 3 — Medición ciega:** en la bandeja, la etiqueta "con señal / sin señal" debe quedar oculta para quien redacta y titula; solo se revela en la revisión semanal. Además, las piezas con señal y sin señal deben rotar por los mismos slots horarios (02:00, 05:30, 10:00, 15:30 PT) en proporción similar.
4.  **Ajuste 4 — Umbrales propios para ABP:** para ABP el volumen mínimo baja a ≥ 1.000 búsquedas en 24 h en una geografía, porque los lanzamientos de nicho premium rara vez superan 5.000. La persistencia se mide en 48 h en vez de 24 h.
5.  **Ajuste 5 — Registro de la señal "negativa":** la bandeja debe registrar también los temas en alza que se descartaron por fuera de universo o por falta de verificación, con su motivo. Sin ese registro, la revisión semanal no puede saber si la señal está filtrando bien o solo confirmando lo que ya se iba a publicar.

### (a) ¿La señal de Trends suma sin degradar el flujo v3?

**Sí, suma, con una condición:** que entre solo después de la doble pasada de verificación. El flujo v3 ya resuelve el problema difícil (qué es verdad y qué es publicable). Trends resuelve un problema distinto y real: entre dos piezas verificadas, cuál interesa más hoy. Ahí la ganancia es concreta: mejor asignación de slots (las piezas con demanda viva ocupan los 12 momentos PT de mayor lectura) y mejor léxico de titular (las rising queries dan la palabra exacta que el lector teclea).

**Dónde se puede perder:**

*   **Pérdida 1 — La caza se vuelve reactiva:** si la pasada de las 02:00 PT empieza por Trending Now en vez de por RSS/panel, el equipo esperará a que Google confirme lo que la prensa primaria ya publicó horas antes. La señal debe leerse en paralelo, no como puerta de entrada.
*   **Pérdida 2 — Contaminación léxica:** usar rising queries tal cual en el titular puede introducir anglicismos o términos de búsqueda ("precio", "cuándo sale", "opiniones") que degradan el registro B2B de la revista. Las queries son insumo, no texto final.
*   **Pérdida 3 — Coste de atención:** leer 5 geografías × 2 categorías en cada una de las 4 pasadas es una carga real. Si la lectura no está automatizada (Adenda 1), el flujo v3 se ralentiza.

### (b) Riesgos: ¿cuáles son reales y cómo se acotan?

| Riesgo | ¿Real? | Acotación |
|---|---|---|
| **Búsqueda ≠ lectura** | Sí, el más importante | La señal solo pondera entre piezas ya verificadas y con titular aprobado por CLIC/REENVÍO. Nunca crea una pieza. La revisión semanal debe medir lectura (tiempo en página o scroll, si está disponible) además de impresiones, no solo impresiones. |
| **Picos efímeros / ruido (deportes, celebridades)** | Sí, pero acotado por el universo | El filtro de universo de la Adenda 3 elimina la mayoría. Queda el ruido *dentro* del universo: un tuit de Elon Musk, un partido con patrocinio de Oracle, un GP de Ferrari. Acotación: exigir que el pico tenga correlato en fuente primaria registrada (nota de prensa, filing, anuncio oficial) en las 24 h previas. Sin correlato, la señal no pesa aunque el volumen sea alto. |
| **Sesgo por país/idioma** | Sí | Los volúmenes absolutos favorecen a US y BR. Acotación: el umbral se evalúa por geografía, no en agregado. Un tema con 1.200 búsquedas en PE pesa igual que uno con 8.000 en US si ambos superan el umbral de su geografía. Además, las rising queries deben leerse en el idioma de la zona (ES para ES/PE/MX, PT para BR). |
| **Sesgo de categoría** | Sí, menor | "Tecnología = cat 20" mezcla consumo, enterprise y gaming. Acotación: la categoría es un primer filtro, pero el filtro decisivo es el universo de marcas de la Adenda 3. |
| **Manipulación / astroturfing** | Bajo, no bloqueante | Picos coordinados existen, pero el requisito de verificación contra fuente primaria y de persistencia en 2 lecturas los neutraliza en la práctica. |

### (c) Umbral mínimo de señal (cifras concretas)

Para que la señal pese en el ranking §3, la candidata debe cumplir **los 4 requisitos a la vez**:

1.  **Volumen:** ≥ 5.000 búsquedas en 24 h en al menos una geografía (TBP). Para temas de nicho B2B (infraestructura, chips, almacenamiento, redes): ≥ 1.000 búsquedas en 24 h si aparece en ≥ 2 geografías. Para ABP: ≥ 1.000 en 24 h en una geografía.
2.  **Persistencia de la curva:** la curva de interés está en ascenso o meseta en al menos 2 lecturas consecutivas de Trending Now separadas por ≥ 2 horas (TBP) o ≥ 6 horas (ABP, por su cadencia más lenta). Un pico de una sola lectura no cuenta.
3.  **Geografías:** la señal vale para el slot de la zona donde se detectó. Para que una pieza reciba prioridad transversal (moverla a un slot de mayor lectura fuera de su zona), debe superar el umbral en ≥ 2 geografías.
4.  **Ventana de horas:** la señal tiene una vida útil de 12 horas desde la primera detección. Pasadas 12 h, la pieza vuelve a su prioridad base, salvo que la curva siga en ascenso (entonces se renueva por 12 h más, una sola vez).

Además: si el tema es "Breakout" (> +5.000% de crecimiento), el requisito de persistencia se reduce a 1 lectura, pero el de volumen se mantiene.

### (d) Medición sin autoengaño (diseño concreto)

**Muestra mínima:** no se decide nada antes de 4 semanas completas de operación. La unidad de análisis es la pieza publicada. Muestra mínima para el primer veredicto: 30 piezas con señal y 30 sin señal por revista (60 por revista, 120 en total). Si a las 4 semanas no se llega, se extiende el periodo hasta completar la muestra, sin decidir antes.

**Variables de confusión y cómo controlarlas:**

*   **Hora de publicación:** estratificar por slot (02:00, 05:30, 10:00, 15:30 PT). Comparar con-señal vs. sin-señal dentro del mismo slot, nunca en agregado.
*   **Marca:** estratificar por tier de marca (Tier 1: NVIDIA, Microsoft, Apple, etc.; Tier 2: resto del universo). Las marcas famosas rinden más con o sin señal.
*   **Formato:** separar piezas con foto propia/infografía de piezas con foto de stock. La foto mueve engagement por sí sola.
*   **Tratamiento:** como exige el Ajuste 3, la etiqueta de señal permanece oculta durante la redacción y la titulación, y los slots se asignan por rotación, no por señal.

**Métrica primaria:** mediana de impresiones de LinkedIn a 7 días por pieza (mediana, no media, para que un viral no distorsione). Métrica secundaria: tasa de interacción (interacciones / impresiones). Si solo hay impresiones, se usa impresiones como proxy, declarándolo.

**Criterio de corte para quedarse o descartar:**

*   **Se queda** si, tras la muestra mínima, la mediana de impresiones de piezas con señal supera a la de sin señal en ≥ +15% dentro del mismo estrato (slot × tier de marca), con la tasa de interacción sin caer más de 10% en relativo.
*   **Se recalibra** si la ventaja está entre +5% y +15%: se ajustan los umbrales (subir el volumen mínimo un 50%) y se corre un segundo periodo de 4 semanas.
*   **Se descarta** si la ventaja es < +5%, o si la ventaja en impresiones viene acompañada de una caída de interacción > 10% (clics vacíos, no lectura), o si la señal no supera el filtro de universo en más del 50% de los casos (la señal no aporta nada que el universo no filtrara ya).

---

### 2. Adenda 1 — Objetivo y diseño del programa

**FRASE-VERIFICACION-ADENDA:** «El programa recolecta y ordena la señal; la noticia la elige la corrida con sus compuertas.»

### Dictamen del diseño del programa: **PASA CON AJUSTES**

**Motivos:** El diseño es correcto en lo esencial: programa determinista, sin tokens, que corre solo en cada pasada y deja la señal lista. Ese patrón (Centinela de Sesiones) ya está probado en la casa. Los ajustes son tres, y son operativos:

1.  **Ajuste 1 — No usar la web con scraping de HTML:** la web de Trends cambia su estructura con frecuencia y exige cookies de sesión que caducan. El mecanismo recomendado es el feed RSS público de Trending Now (`https://trends.google.com/trending/rss?geo=XX`), que es estable, no exige autenticación y devuelve título, volumen aproximado y hora. Para las rising queries, usar el endpoint interno de "Explorar" con `NID` de sesión obtenido de una visita previa a `trends.google.com`, con degradación limpia si falla (ver mecanismo abajo).
2.  **Ajuste 2 — Contradicción de frecuencia:** la Adenda 1 dice "corre solo en cada pasada" (4 veces al día) y la Adenda 2 dice que el panel se regenera cada 30 min. Hay que fijar: el programa recolecta 4 veces al día; el panel muestra la última tabla válida con su hora de lectura y un indicador de frescura (verde < 4 h, ámbar 4–8 h, rojo > 8 h). El panel nunca dispara recolección.
3.  **Ajuste 3 — Presupuesto asimétrico:** TBP consume el 80% del cupo de rising queries y ABP el 20%, en línea con la prioridad de Sergio. Sin este reparto, ABP puede agotar el cupo en lanzamientos menores.

### Mecanismo de lectura programática recomendado (con parámetros de ritmo anti-límite)

**Mecanismo:** Python puro (`requests` + `xml.etree` para el RSS; `requests` con sesión persistente para el endpoint de Explorar). Dos fases por pasada:

*   **Fase 1 — Descubrimiento (RSS, sin riesgo):** 5 peticiones, una por geografía (US, BR, MX, ES, PE), a `https://trends.google.com/trending/rss?geo=XX`. Sin cookies, sin autenticación.
*   **Fase 2 — Enriquecimiento (rising queries, con riesgo controlado):** solo para los temas que pasaron el filtro de universo y superaron el umbral de volumen de la Fase 1, con un máximo de 8 temas por pasada. Una petición por tema al endpoint de Explorar, con la cookie `NID` obtenida de una visita previa a la home de Trends.

**Parámetros de ritmo anti-límite:**

| Parámetro | Valor |
|---|---|
| Concurrencia | Estrictamente secuencial (1 hilo) |
| Pausa entre peticiones RSS | 3–5 segundos (aleatoria uniforme) |
| Pausa entre peticiones de enriquecimiento | 10–15 segundos (aleatoria uniforme) |
| Pausa entre Fase 1 y Fase 2 | 30–60 segundos |
| Lote máximo por pasada | 5 geografías (Fase 1) + 8 temas (Fase 2) = 13 peticiones como máximo |
| Timeout | 10 s de conexión, 30 s de lectura |
| Ante HTTP 429 | Parada inmediata de toda la pasada; marcar la tabla como `DEGRADADO_429`; no reintentar hasta la siguiente pasada programada (mínimo 60 min de enfriamiento) |
| Ante errores 5xx o de red | 1 reintento tras 30 s; si persiste, saltar esa geografía/tema y seguir con el resto |
| Ante cambio de estructura | Si el RSS deja de devolver `ht:approx_traffic` o cambia el formato, el programa registra el fallo, conserva la última tabla válida y avisa; no inventa datos |

**Salida:** una tabla (JSON o CSV) por pasada con: `tema`, `revista`, `geografia`, `volumen`, `tendencia` (subiendo/estable/bajando), `hora_lectura_PT`, `rising_queries` (hasta 5), `fuente_rss_titular`. La tabla se escribe en el mismo directorio que el panel lee en su regeneración de 30 min.

### Frontera de decisión programa/corrida

**La frontera del borrador está bien puesta en su principio, pero hay que mover una cosa:** el filtrado por categoría de Google no debe hacerlo el programa, porque las categorías de Trends son inestables (un chip de NVIDIA puede caer en "Entretenimiento" o en "Tecnología" según el día). El programa filtra por universo de marcas (lista cerrada de la Adenda 3) y ordena por volumen. La desambiguación de homónimos ("Apple" la fruta/empresa, "Meta" la empresa/prefijo) no la resuelve el programa: la marca como ambigua y pasa el titular del RSS a la corrida, que decide.

**Qué decide el programa:** recolectar, filtrar por universo de marcas, ordenar por volumen/crecimiento, registrar hora de lectura, marcar estado (OK / DEGRADADO_429 / SIN_DATOS).

**Qué no decide nunca:** elegir la noticia, verificar contra fuente primaria, titular, asignar slots, ni descartar una pieza por falta de señal.

**Confianza (Adenda 1): 82/100**

---

### 3. Adenda 2 — Punto de integración: el panel de prensa

**FRASE-VERIFICACION-ADENDA-2:** «La señal vive donde la caza ya mira: un bloque de Tendencias en el panel de prensa, sin superficie nueva.»

### Dictamen de superficie: **PANEL CON AJUSTES**

**Motivos:** El panel de prensa es la superficie correcta: las cazas ya lo barren en cada pasada y Sergio lo mira de primera mano. No hay que crear superficie nueva. Los ajustes son de presentación y de ciclo de vida:

1.  **Ajuste 1 — Separar por revista:** el bloque debe dividirse en dos sub-tablas visibles, TBP y ABP, con un tope de 10 filas activas cada una. Mezclarlas obliga a la caza a filtrar mentalmente.
2.  **Ajuste 2 — Indicador de frescura y estado:** cada regeneración de 30 min muestra la hora de la última lectura y el estado del recolector (OK / DEGRADADO_429 / SIN_DATOS), con semáforo (verde < 4 h, ámbar 4–8 h, rojo > 8 h).
3.  **Ajuste 3 — Poda automática:** las filas con más de 12 horas desde su lectura, o con la curva en caída, se mueven a una sección plegada ("Señales vencidas") y no cuentan en el tope de 10 filas.

### Lista final exacta de columnas mínimas del bloque «Tendencias»

Las cinco propuestas no bastan: falta el estado de la curva (sin él no se puede aplicar el paso 4 del flujo, el "momento") y falta la marca que activó el filtro (sin ella no se sabe si la señal es de universo o de ruido). Lista final exacta (8 columnas):

1.  `tema_en_alza`
2.  `revista` (TBP / ABP)
3.  `geografia` (US / BR / MX / ES / PE)
4.  `marca_universo` (marca canónica de la Adenda 3 que activó el filtro)
5.  `volumen_fuerza` (banda de tráfico, ej. "5.000+"; y nivel ALTO/MEDIO frente al umbral de su tier)
6.  `estado_curva` (NUEVA / SUBIENDO / ESTABLE / CAYENDO)
7.  `consultas_en_alza` (hasta 5 rising queries; vacío si solo corrió la Fase 1)
8.  `hora_lectura_PT` (timestamp en PT de la última recolección)

**Confianza (Adenda 2): 88/100**

---

### 4. Adenda 3 — Universo de marcas de cada revista

**FRASE-VERIFICACION-ADENDA-3:** «La señal solo pesa dentro del universo: marca y línea de cada revista mandan sobre el volumen.»

### Dictamen del universo de marcas: **CONFIRMAR CON AJUSTES**

**Motivos:** El principio es correcto y el universo está bien construido en su núcleo (infraestructura TI, IA, nube para TBP; premium, deportivos, eléctricos y generalistas para ABP). Pero hay vacíos que, si no se corrigen, dejarán fuera señales que la revista sí debería captar:

**TBP — marcas que faltan:**

*   **TSMC y ASML:** el cuello de botella físico de toda la cadena de IA. Sus anuncios mueven a NVIDIA, AMD e Intel. Sin ellas, la caza pierde la causa raíz de muchos picos.
*   **CrowdStrike y Cloudflare:** ciberseguridad e infraestructura de borde con alta frecuencia de noticias y picos profesionales reales.
*   **Arista Networks:** redes de centros de datos de IA, actor central junto a Cisco y Broadcom.
*   **DeepSeek:** genera picos recurrentes desde 2025 con impacto directo en costes de inferencia. (Qwen/Alibaba Cloud, en menor medida, también.)

**TBP — regla de frontera:** Tesla y SpaceX solo pesan en TBP cuando el pico es de IA/supercómputo/robótica (Dojo, Optimus, FSD) o de conectividad satelital (Starlink). Todo lo demás es ABP o fuera de universo.

**TBP — alias obligatorios:** el diccionario debe mapear productos a empresa: ChatGPT → OpenAI, Claude → Anthropic, Gemini → Google, Grok → xAI, Copilot/Azure → Microsoft, Blackwell/Rubin → NVIDIA, ProLiant/GreenLake → HPE, Starlink → SpaceX. Sin esto, más de la mitad de las señales útiles no se detectan.

**ABP — marcas que faltan:**

*   **BYD y MG:** el segmento EV chino es el de mayor crecimiento en búsquedas en LatAm, ES y BR. Omitirlo es dejar fuera el tema con más demanda viva en las zonas de la revista.
*   **Hyundai, Kia y Genesis:** ausentes por completo pese a liderar eléctricos e híbridos en MX y US.
*   **Volkswagen:** pilar de volumen en ES, BR y MX; su ausencia es un hueco de cobertura generalista.
*   **Rivian y Lexus:** Rivian completa el EV estadounidense; Lexus cubre el lujo japonés.

**ABP — despliegue de Stellantis:** no basta "Stellantis (y sus marcas)". El diccionario debe listar las marcas operativas (Jeep, Dodge, Chrysler, Peugeot, Citroën, Opel, Fiat, Alfa Romeo, Maserati, Ram) porque el lector busca por marca, no por grupo.

**ABP — regla de frontera:** Tesla en ABP solo por autos (lanzamientos, autonomía, precios, recalls). Excluir picos de Fórmula 1 sin modelo de calle implicado.

**Confianza (Adenda 3): 85/100**

---

### Resumen ejecutivo (veredicto consolidado)

| Parte | Dictamen | Confianza |
|---|---|---|
| Expediente (flujo v1, a–d) | **PASA CON AJUSTES** (5 ajustes) | 85/100 |
| Adenda 1 (programa) | **PASA CON AJUSTES** (3 ajustes) | 82/100 |
| Adenda 2 (panel) | **PANEL CON AJUSTES** (3 ajustes) | 88/100 |
| Adenda 3 (universo) | **CONFIRMAR CON AJUSTES** | 85/100 |

**Idea central:** el flujo es bueno y la jerarquía es la correcta (verificación > línea > señal). Los ajustes no cambian el diseño, lo hacen operable: umbrales numéricos, medición ciega, frecuencia resuelta, columnas con estado de curva y universo completado con TSMC, ASML, CrowdStrike, Cloudflare, DeepSeek, BYD, Hyundai/Kia, Volkswagen y Rivian/Lexus.
