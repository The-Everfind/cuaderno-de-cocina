# Acta de cierre — Ronda del board: consulta «flujo de búsqueda según Google Trends para las dos revistas» (2026-12-01)

Ronda ejecutada el 2026-12-01. URLs fijadas a commit: HEAD `aeb4bb4f59b0af9bed0160f2366213f19622936d` del repo The-Everfind/cuaderno-de-cocina (expediente + adendas 1, 2 y 3 bajo `expedientes/`). Desviación registrada: las copias locales de la cola no estaban en disco al abrir la ronda; se recuperaron íntegras desde las URLs crudas fijadas al SHA y se verificaron las cuatro frases contra el cuerpo de la orden. Sergio fuera del flujo: esta acta dictamina; el cableado lo hace el frente de LinkedIn con esta acta. Nada se cableó ni se construyó en esta ronda.

## (0) Constancia de contexto completo

El dictamen se hizo con el CONTEXTO COMPLETO, marcas incluidas (skill de contexto completo al juez): cada asiento recibió el expediente y sus tres adendas — la Adenda 3 con el universo completo de marcas de The Buyer's Pulse y de Auto Buyer's Pulse y la regla «la señal solo pesa dentro del universo» — y las respuestas citan literalmente las cuatro frases de verificación (expediente, adenda, adenda 2 y adenda 3), salvo DeepSeek, que solo pudo leer las adendas 2 y 3 (ver §6).

## (1) Dictamen convergente del FLUJO: **PASA CON AJUSTES** (unánime entre los que votaron el expediente)

Votos del expediente:
- Gemini — PASA CON AJUSTES (88)
- ChatGPT — PASA CON AJUSTES (85)
- Claude — PASA CON AJUSTES (80)
- Qwen — PASA CON AJUSTES (95)
- MiniMax — PASA CON AJUSTES (88)
- NotebookLM — PASA CON AJUSTES (95)
- Perplexity — PASA CON AJUSTES (78)
- Mistral — PASA CON AJUSTES (84)
- Cohere (API) — PASA CON AJUSTES (90)
- DeepSeek — sin voto en esta parte (no pudo leer el expediente; §6)

### Ajustes convergentes, redactados como cambios exactos al borrador v1

1. **Paso 0 nuevo — filtro de universo antes que categoría.** Se elimina la dependencia de la categoría de Google Trends como filtro (el expediente cita «Tecnología = cat. 20»; Claude advierte que en la taxonomía pública la cat. 20 es Clima y Tecnología es la 18, y MiniMax verificó en vivo que el parámetro `cat` no tiene efecto en el servidor). El primer y decisivo filtro es el diccionario de marcas y alias del universo de cada revista (Adenda 3, con los ajustes del §4). La categoría queda, a lo sumo, como metadato.
2. **Umbral cuantitativo obligatorio (nuevo paso 2 bis).** Ninguna candidata recibe peso de señal sin cumplir simultáneamente las compuertas del umbral acordado (abajo). Sin umbral no hay ponderación: se acaba la decisión por intuición de cada pasada.
3. **La señal es solo desempate acotado.** Opera únicamente entre candidatas con el mismo nivel de verificación y puntuación base §3 equivalente; tope: mover como máximo 1 posición en §3 o bonificación máxima de +15 % del puntaje. La ausencia de señal NUNCA resta puntos (regla anti-penalización B2B de Gemini, convergente con el resto).
4. **Paso 4 con condición de ángulo propio.** Una pieza con señal solo gana prioridad de slot si aporta un ángulo no cubierto por la cobertura que ya circula (dato, contexto o comparativa propios). Si es el mismo titular que ya publicaron otros, la señal no la prioriza aunque la curva suba.
5. **Paso 3 con tope léxico.** Las rising queries son insumo, no texto: máximo 1 término de búsqueda por titular (MiniMax), solo en el idioma de la zona destino y solo si coincide con el hecho verificado; prohibido forzar traducciones literales y léxico de búsqueda («precio», «cuándo sale», «opiniones») que degrade el registro; la compuerta CLIC/REENVÍO y la fórmula literal del v3 mandan.
6. **Correlato en fuente primaria.** El pico debe tener correlato en una fuente primaria registrada en las 24 h previas; sin correlato, la señal no pesa aunque el volumen sea alto. Acota el ruido dentro del universo (tuits, GP de Ferrari/McLaren, patrocinios de Oracle, picos por outage/login/soporte — lista negativa determinista propuesta por Gemini: down, login, soporte, cupón, oferta, acción hoy).
7. **Umbrales y cadencia propios para ABP.** Volumen mínimo reducido (ver umbral) y persistencia medida en ventana ampliada (≥ 6 h entre lecturas; ventana de señal de 48 h según ChatGPT/MiniMax). ABP deja de ser «mismo esquema».
8. **Registro de la señal negativa.** La bandeja registra también los temas en alza descartados (fuera de universo o sin verificación) con su motivo; sin ese registro la medición no puede saber si el filtro funciona.
9. **La caza no consulta Trends en vivo.** La señal se lee en paralelo desde la tabla pre-recolectada por el programa (§2), nunca como puerta de entrada de la pasada ni como consulta síncrona a la web.

### Umbral mínimo de señal acordado (cifras)

Compuertas simultáneas (núcleo convergente ChatGPT/Claude/Qwen/Perplexity/Mistral, con la escala por tiers de Gemini/MiniMax como refinamiento adoptado):

- **G0 Universo:** coincidencia exacta con marca canónica o alias de producto del universo (§4). Fuera de universo no hay señal, tenga el volumen que tenga.
- **G1 Volumen (24 h):** TBP general ≥ 5.000 en ≥ 1 geografía; nicho B2B (infraestructura, chips, almacenamiento, redes) ≥ 1.000 si aparece en ≥ 2 geografías; ABP ≥ 1.000 en ≥ 1 geografía. Refinamiento por tiers cuando el dato lo permita (Gemini): Tier 1 US/BR ≥ 5.000 (técnico ≥ 2.000) · Tier 2 MX/ES ≥ 2.000 (técnico ≥ 1.000) · Tier 3 PE ≥ 500 (técnico ≥ 200). MiniMax propuso bandas más altas (20.000/10.000/2.000): queda como desacuerdo abierto (§5); se adopta el núcleo convergente, no la banda máxima.
- **G2 Crecimiento:** rising queries ≥ +100 % en 24 h o etiqueta Breakout (> +5.000 %); Gemini/MiniMax pidieron ≥ +150 % (desacuerdo menor, §5). Breakout reduce la persistencia a 1 lectura, nunca el volumen.
- **G3 Persistencia:** curva en ascenso o meseta en ≥ 2 lecturas consecutivas separadas ≥ 2 h (TBP) o ≥ 6 h (ABP). Un pico de una sola lectura no cuenta.
- **G4 Geografías:** la señal vale para el slot de su zona; prioridad transversal exige superar el umbral en ≥ 2 geografías.
- **G5 Ventana:** vida útil de 12 h desde la primera detección; renovable una sola vez por 12 h más si la curva sigue en ascenso (máx. 18 h en lanzamientos/eventos multidia, Gemini/MiniMax). Pasada la ventana, la señal expira y no pondera. La fuerza se evalúa relativa dentro de su geografía (percentil local), nunca por volumen absoluto comparado entre países.

### Diseño de la medición semanal acordado

La «revisión semanal» del borrador se sustituye por medición por cohortes (la revisión semanal queda como vistazo, sin poder de veredicto):

- **Muestra mínima antes de cualquier veredicto:** 4 semanas completas y 30 piezas con señal + 30 sin señal por revista (núcleo convergente; Gemini/MiniMax pidieron 40 por brazo — desacuerdo abierto, §5). Si no se alcanza, el periodo se extiende; nunca se decide con menos.
- **Medición ciega:** la etiqueta con/sin señal permanece oculta durante redacción y titulación; los slots se asignan por rotación, no por señal.
- **Estratificación obligatoria:** revista × slot PT (02:00 · 05:30 · 10:00 · 15:30) × tier de marca × formato (foto propia vs. stock). Solo se compara dentro del mismo estrato.
- **Métrica primaria:** mediana (no media) de impresiones de LinkedIn a 7 días; secundaria: tasa de interacción (interacciones/impresiones); lectura (tiempo/scroll) como métrica de control cuando esté disponible — búsqueda ≠ lectura es el riesgo principal reconocido por todos.
- **Criterio de corte:** SE QUEDA si la mediana supera en ≥ +15 % al mismo estrato sin señal sin caída de interacción > 10 % (Gemini/MiniMax: ≥ +20 % sostenido en 2 periodos de 4 semanas — desacuerdo abierto, §5; se adopta +15 % como piso y +20 %/doble periodo como confirmación). SE RECALIBRA si la ventaja está entre +5 % y +15 % (subir el volumen mínimo un 50 % y correr un segundo periodo de 4 semanas). SE DESCARTA si la ventaja es < +5 %, si la interacción cae > 10 %, o si la señal no supera el filtro de universo en más del 50 % de los casos.

## (2) Dictamen convergente del DISEÑO DEL PROGRAMA: **PASA CON AJUSTES** (unánime)

Votos: Gemini (85) · ChatGPT (82) · Claude (70) · Qwen (92) · MiniMax (92) · NotebookLM (94) · Perplexity (74) · Mistral (85) · Cohere (95). DeepSeek sin voto en esta parte (§6).

### Mecanismo de lectura recomendado y parámetros anti-límite

Programa determinista en Python puro, sin tokens, en dos capas por pasada, con degradación limpia:

- **Capa 1 — Descubrimiento:** feed RSS público de Trending Now `https://trends.google.com/trending/rss?geo={GEO}` — 5 peticiones por pasada (US, BR, MX, ES, PE), sin cookies ni autenticación; entrega título, `ht:approx_traffic`, `pubDate` y `ht:news_item`. MiniMax verificó en vivo una vía primaria alternativa — el HTML embebido de `/trending` (registro `ds:0`, con tráfico absoluto, crecimiento % y consultas relacionadas) — y que `/explore` está bloqueado por robots.txt y el CSV de exportación da 404: se adopta RSS como ruta estable acordada y el HTML embebido `ds:0` como capa primaria opcional/respaldo según lo verificado por MiniMax; en ambos casos, prohibido `pytrends` (archivado, endpoints 404) y prohibido depender de `/explore`.
- **Capa 2 — Enriquecimiento (rising queries), quirúrgico y degradable:** solo para temas que pasaron G0+G1, máximo 8 temas por pasada, 1 petición por tema (endpoint interno con NID, o consultas relacionadas del registro `ds:0` cuando se use esa capa). Si falla o devuelve 429, la pasada conserva íntegra la Capa 1 y marca las rising queries como «no disponibles», sin abortar. Presupuesto asimétrico: 80 % del cupo de enriquecimiento a TBP, 20 % a ABP.
- **Frecuencia resuelta:** el programa recolecta SOLO en las 4 pasadas de caza (02:00 · 05:30 · 10:00 · 15:30 PT); el panel se regenera cada 30 min mostrando la última tabla válida con su hora de lectura y estado — el panel nunca dispara recolección.
- **Parámetros anti-límite acordados:** concurrencia estrictamente secuencial (1 hilo); pausa entre peticiones RSS 3–5 s aleatoria (MiniMax: 8–15 s en su capa HTML; NotebookLM: 6–12 s con jitter — se adopta 3–5 s RSS y el rango mayor para cualquier capa HTML); pausa entre peticiones de enriquecimiento 10–15 s (Gemini 12–20 s); pausa entre capas 30–60 s; lote máximo por pasada 13 peticiones (5 + 8); timeout 10 s conexión / 30 s lectura (Gemini: 5/15 s); ante HTTP 429/403/CAPTCHA: parada dura inmediata, 0 reintentos en ráfaga, tabla marcada `DEGRADADO_429`, enfriamiento mínimo 60 min (NotebookLM/MiniMax: 120 min) y se espera a la siguiente pasada; ante 5xx o error de red: máximo 1 reintento tras 30–60 s y, si persiste, se omite esa geografía/tema y se sigue; si el formato cambia, el programa conserva la última tabla válida y avisa — nunca inventa datos.
- **Salida del programa (tabla de señal por pasada):** las 8 columnas del §3 más el estado del recolector; persistencia local en archivo estructurado (JSON/SQLite) que el panel consume en su regeneración.

### Frontera de decisión programa/corrida (tal como debe construirse)

- **Decide el programa:** recolectar; filtrar por universo de marcas/alias (NO por categoría de Google); ordenar por señal (volumen/crecimiento, con fuerza relativa por geografía); registrar hora de lectura; marcar estado (OK / DEGRADADO_429 / SIN_DATOS) y ambigüedad de homónimos adjuntando el titular de contexto (`ht:news_item`).
- **No decide nunca el programa:** elegir la noticia, verificar contra fuente primaria, desambiguar homónimos (eso lo resuelve la corrida con el titular adjunto), titular, asignar slots, ni descartar una pieza por falta de señal. La ausencia de señal nunca penaliza.
- **Decide la corrida, con sus compuertas:** todo lo editorial (verificación, línea, titular CLIC/REENVÍO, momento/slot con la condición de ángulo propio).

## (3) Dictamen de SUPERFICIE: el bloque «Tendencias» VA en el panel de prensa — **CONFIRMAR EL PANEL, con los ajustes de presentación convergentes**

Votos: PANEL CON AJUSTES — Gemini (92), ChatGPT (88), Claude (75), Qwen (94), Perplexity (82), Mistral (88), Cohere (100). CONFIRMAR EL PANEL (sin ajustes de ubicación; ajustes solo de presentación) — DeepSeek (78), MiniMax (93), NotebookLM (98). Ningún voto propuso otra superficie: el Centro de Control es vista de estado y la bandeja de kits es contenedor de producción, no de señales (DeepSeek/MiniMax/NotebookLM, expreso).

Ajustes de presentación que se adoptan al construir: (i) dos sub-tablas visibles, TBP y ABP, con tope de 10 filas activas cada una (MiniMax: 10–15); (ii) cabecera con hora de la última lectura real y estado del recolector (OK / DEGRADADO_429 / SIN_DATOS) con semáforo de frescura (verde < 4 h, ámbar 4–8 h, rojo > 8 h); (iii) poda automática: filas vencidas (> 12 h, o > 18 h según Gemini/MiniMax, o con curva en caída) pasan a sección plegada «Señales vencidas» y no cuentan en el tope.

### Lista final exacta de columnas mínimas del bloque «Tendencias» (8 columnas, convergencia de 9 votos)

1. `tema_en_alza`
2. `revista` (TBP / ABP)
3. `geografia` (US / BR / MX / ES / PE)
4. `marca_universo` (marca canónica del universo que activó el filtro; con marca de ambigüedad si aplica)
5. `volumen_fuerza` (banda de tráfico aproximado + nivel ALTO/MEDIO frente al umbral de su tier)
6. `estado_curva` (NUEVA / SUBIENDO / ESTABLE / CAYENDO, con horas desde el inicio del pico)
7. `consultas_en_alza` (hasta 3–5 rising queries; vacío si solo corrió la capa de descubrimiento)
8. `hora_lectura_PT` (timestamp PT de la última recolección real)

Desacuerdos menores registrados (§5): Gemini añade una 9.ª columna, `contexto_titular` (titular de `ht:news_item` para desambiguar de un vistazo) — se recomienda adoptarla como columna de apoyo porque la desambiguación de homónimos depende de ella; NotebookLM propuso 6 columnas agrupadas (tema+consulta, revista+geografía unidas), que la mayoría rechazó expresamente por dificultar el filtrado.

## (4) Dictamen del UNIVERSO de marcas: **CONFIRMAR CON AJUSTES** (unánime, 10 votos)

Votos: Gemini TBP/ABP (90) · ChatGPT (85) · Claude (80) · DeepSeek (72) · Qwen (93) · MiniMax (82) · NotebookLM (96) · Perplexity (72) · Mistral (80) · Cohere (98). La regla rectora queda intacta: la señal solo pesa dentro del universo; marca y línea mandan sobre el volumen.

### Ajustes adoptados — The Buyer's Pulse

- **Altas:** TSMC · ASML · CrowdStrike · Cloudflare · Arista Networks · DeepSeek (convergencia total o casi total). Además: Red Hat (Gemini, MiniMax), Qwen/Alibaba Cloud (Gemini, MiniMax), Snowflake (solo NotebookLM — queda como propuesta no convergente, §5).
- **Frontera Tesla/SpaceX en TBP:** solo pesan por IA/supercómputo/robótica (Dojo, Optimus, FSD/xAI) o conectividad satelital e infraestructura de telecomunicaciones (Starlink). Ventas, precios y recalls de Tesla son ABP; lanzamientos aeroespaciales generales de SpaceX quedan fuera.
- **Alias de producto obligatorios en el diccionario del programa:** ChatGPT → OpenAI · Claude → Anthropic · Gemini → Google · Grok → xAI · Copilot/Azure → Microsoft · Blackwell/Rubin → NVIDIA · ProLiant/GreenLake → HPE · Starlink → SpaceX. Sin alias se pierde más de la mitad de las señales útiles (el lector busca por producto, no por empresa).

### Ajustes adoptados — Auto Buyer's Pulse

- **Altas:** BYD · MG · Hyundai · Kia · Genesis · Volkswagen · Rivian · Lexus (convergencia total o casi total). Además: Subaru (Gemini, MiniMax), Geely/Zeekr y Chery (Gemini, MiniMax), Xiaomi Auto (solo NotebookLM — propuesta no convergente, §5); despliegue de Volkswagen a SEAT/Cupra/Škoda (MiniMax).
- **Despliegue obligatorio de Stellantis:** el diccionario lista las marcas operativas — Jeep, Dodge, Chrysler, Peugeot, Citroën, Opel, Fiat, Alfa Romeo, Maserati, Ram — porque el lector busca por marca, no por grupo.
- **Frontera Tesla en ABP:** solo autos (lanzamientos, autonomía, precios, recalls); su vertiente IA/robot es TBP. Se excluyen los picos de Fórmula 1 sin modelo de calle implicado (aplica también a Ferrari/McLaren y demás marcas del universo).

## (5) Desacuerdos que quedan abiertos

1. **Bandas de volumen G1:** núcleo adoptado ≥ 5.000/≥ 1.000 (mayoría) frente a bandas por tier más altas de MiniMax (US/BR ≥ 20.000, MX/ES ≥ 10.000, PE/PT ≥ 2.000) y la escala fina de Gemini (con PE ≥ 500). Se adopta el núcleo con el refinamiento por tiers de Gemini; la banda de MiniMax queda como candidata a recalibración si la medición muestra ruido.
2. **Crecimiento mínimo G2:** +100 % (mayoría) frente a +150 % (Gemini, MiniMax). Adoptado +100 %; +150 % queda como umbral de recalibración.
3. **Muestra mínima de medición:** 30 por brazo por revista (mayoría) frente a 40 por brazo (Gemini, MiniMax). Adoptado 30 como piso de primer veredicto; 40 como muestra de confirmación.
4. **Criterio de «se queda»:** +15 % (mayoría) frente a +20 % sostenido en 2 periodos de 4 semanas (Gemini, MiniMax). Adoptado +15 % como piso y +20 %/doble periodo como confirmación de permanencia.
5. **Capa primaria del programa:** RSS como ruta estable (mayoría) frente a HTML embebido `ds:0` como primaria con RSS de respaldo (MiniMax, con verificación en vivo de robots.txt, ineficacia de `cat` y 404 del CSV). No bloquea: ambas capas están adoptadas y el orden primario/respaldo lo fija el frente al construir, con la evidencia de MiniMax sobre la mesa. Relacionado: la disponibilidad real de rising queries sin `/explore` (bloqueado por robots) queda como riesgo técnico abierto — Claude bajó su confianza de la Adenda 1 a 70 por depender del endpoint interno con NID.
6. **Columnas 9 vs. 8 vs. 6:** adoptadas las 8 convergentes; la 9.ª de Gemini (`contexto_titular`) recomendada como apoyo; las 6 agrupadas de NotebookLM no adoptadas.
7. **Altas de un solo voto:** Snowflake en TBP (NotebookLM) y Xiaomi Auto en ABP (NotebookLM) — no convergentes; quedan a criterio del frente de LinkedIn al cablear el diccionario.
8. **Dato del expediente a corregir:** «Tecnología = cat. 20» — Claude sostiene que la cat. 20 es Clima y Tecnología es la 18; MiniMax verificó que `cat` no tiene efecto en el servidor. Con el Ajuste 1 del §1 (la categoría no filtra), el error queda sin efecto operativo, pero el expediente debe corregirse en su próxima edición.

## (6) Sin voto, con causa

- **GLM — sin voto (cuota agotada en ambas vías):** API con un intento: HTTP 429, código 1305 (sobrecarga). Web chat.z.ai con textos pegados: «Quota exhausted — Your daily usage quota for this feature has been exhausted» (cuenta gratuita). Sin reintentos en caliente, por ritmo anti-límite.
- **Kimi — sin voto (pared de login):** un intento en kimi.com; al enviar se abrió la pared de login (WeChat QR / teléfono / SSO); no hay envío como invitado. (El borrador residual de una ronda anterior que traía el compositor se limpió antes de enviar; nada se envió de él.)
- **Grok — sin voto (bloqueo):** un intento en grok.com; la página devolvió «Your request was blocked.» sin interfaz utilizable.
- **Copilot — sin voto (no intentado, por orden):** canal inoperante; excluido de la operación del board el 2026-12-01. No se intentó, según la instrucción de la ronda.
- **Mistral — votó:** contra lo previsto (su límite se liberaba 12:56 PM PT), su único intento anterior a esa hora sí produjo dictamen completo; consta como voto válido.
- **DeepSeek — voto parcial:** votó Adenda 2 (CONFIRMAR EL PANEL, 78) y Adenda 3 (CONFIRMAR CON AJUSTES, 72); no votó expediente ni Adenda 1 porque su fetch propio devolvió error (declaró HTTP 500) en esas dos URLs, que estaban vivas y legibles en el navegador. Asiento solo-URL por asignación: no se le pegaron textos en esta ronda.

Respuestas íntegras por IA: `respuestas/trends-<ia>-2026-12-01.md` en este repo (cohere, gemini, chatgpt, claude, deepseek, qwen, minimax, notebooklm, perplexity, mistral, glm, kimi, grok, copilot).
