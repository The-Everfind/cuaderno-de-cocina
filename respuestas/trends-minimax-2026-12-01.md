# DICTAMEN DEL BOARD — Google Trends para The Buyer's Pulse y Auto Buyer's Pulse

Expediente `consulta-google-trends-revistas-2026-12-01.md` + Adenda 1 + Adenda 2 + Adenda 3
Fecha: 2026-12-01 · Emitido por: IA dictaminante (board)

---

## 0. Verificación en vivo realizada hoy (documenta, no se re-discute)

1. **robots.txt de trends.google.com** (leído hoy):
   `User-agent: *` / `Disallow: /explore?` / `Disallow: /trends/explore?`.
   ⇒ la superficie **Explorar** (comparar temas · rising queries) **no es legible programáticamente**; `/trending` y `/trending/rss` sí lo son.
2. **RSS oficial funciona**: `https://trends.google.com/trending/rss?geo=XX` → 10 ítems por país con `ht:approx_traffic`, `pubDate` (offset PT) y `ht:news_item` (título, URL, fuente, fecha) de las noticias de cada tendencia. Acepta `geo`; **ignora `cat` y `hours`**.
3. **El dato de Trending Now llega embebido en el propio HTML**, dentro de `AF_initDataCallback({key:'ds:0'…})`. Campos verificados del registro: `[0]` título · `[2]` geo · `[3]` epoch de arranque · `[6]` tráfico absoluto · `[8]` crecimiento % · `[9]` array de consultas relacionadas (trend breakdown) · `[11]` ids de noticias · `[12]` título normalizado. `hours` **sí** se aplica server-side (US: 24 h = 69 registros, 4 h = 33, 48 h = 86); `geo` funciona.
4. **El parámetro de categoría no tiene efecto**: `cat=`, `category=` y `ns=` devuelven **los mismos 69 registros con los mismos títulos** (probado 18, 19, 20 y 5). El filtro por categoría de la UI es del lado del cliente ⇒ **la línea la clasifica el programa, localmente**.
5. **El CSV export no es usable**: `/trending/csv?geo=US` → 301 → `/trends/trending/csv?geo=US` → **404**.
6. La API oficial sigue en alfa cerrada (verificado en el expediente). RSS y `ds:0` no son "API oficial": son superficies web del propio proveedor.
7. **Pure Storage → Everpure**: renombre efectivo el **23-feb-2026**; ticker PSTG sin cambios desde el 05-mar-2026. El paréntesis de la Adenda 3 es correcto y desde esa fecha las consultas en Trends ya usan "Everpure" ⇒ hacen falta **las dos claves**.
8. **Contaminación de partida, medida hoy**: las primeras tendencias de US 24 h son "michael caine", "haloti ngata", "nme", "ftc", "chi", "panthers vs buccaneers", "ukraine vs england", "philadelphia marathon"; el top-10 de BR es íntegramente portugués (fútbol, política). **Cero solape con el universo de TBP y de ABP.** ⇒ el valor de Trends para estas dos revistas está en la **cola larga** (2K–20K búsquedas), no en el titular; y el primer filtro de ruido es el universo.

---

# PARTE I — EXPEDIENTE

## 1. FRASE-VERIFICACION (literal)

> «La señal no manda: Trends pondera entre verificadas, nunca sustituye la verificación ni la línea editorial.»

## 2. Dictamen: **PASA CON AJUSTES** (9 ajustes, nombrados uno a uno)

El borrador acierta en su arquitectura: Trends entra como **señal adicional**, no como reemplazo, y la separación verificación/señal es correcta en el spirit. Degrada el flujo v3 en tres puntos concretos: (i) deja que la señal **cree** candidatas, (ii) le da poder de ordenación **sin techo** en §3, (iii) no distingue "señal cero" de "señal no disponible". Los ajustes A1–A9 cierran eso y dan las cifras de (c).

- **A1 — Trends no genera candidatas.** El cruce del punto 2 se muda a la corrida: la señal solo **modifica orden y slot** de una candidata que ya verificó fuente primaria. Ningún tema de Trends entra en la bolsa de candidatas por volumen.
- **A2 — Techo en el poder de la señal dentro de §3.** La señal promueve **como máximo un escalón (C→B)** y **nunca promueve a A** ni crea candidata de nivel A. El primer slot de cada momento se decide sin Trends.
- **A3 — Umbrales numéricos** (los de (c)): volumen, persistencia, número de geografías, frescura y estado de curva.
- **A4 — El lever principal es de momento, no de tema.** El punto 4 se acota: **+1 posición como máximo dentro del mismo momento** de los 12 PT; nunca cambia de momento; el esquema de 12 momentos no se toca.
- **A5 — La consulta en alza entra como vocabulario, nunca como afirmación.** (i) Las compuertas CLIC/REENVÍO y de foto se evalúan **antes** de aplicar la consulta, de modo que la consulta no pueda rescatarlas; (ii) la consulta no puede portar una afirmación de *popularidad* ("lo más buscado", "subiendo") que la pieza verificada no sostenga; (iii) prohibido clickbait, como ya estaba.
- **A6 — Los volúmenes son absolutos y por cubos; los umbrales se aplican en su contexto.** El campo de tráfico es absoluto (1M+, 500K+, 100K+, 50K+, 20K+…), no un índice 0–100: **no se comparan volúmenes entre geografías ni entre ventanas**.
- **A7 — "Sin señal" ≠ "señal no disponible".** Tres estados: `vigente` / `no disponible` (fallo de lectura o > 6 h) / `nula` (leída y sin tema que pase umbrales). Nunca se rellena con datos viejos presentados como frescos.
- **A8 — Medición rediseñada** (la de (d)): la comparación con-señal vs. sin-señal "de la semana 1" no es válida.
- **A9 — Auditoría de la señal.** La bandeja registra por pieza el `id` del snapshot del que salió su señal (consulta, geo, tráfico, crecimiento, hora) y **si la señal le movió el slot o el escalón de §3**. Sin ese registro no hay medición auditable.

## 3. (a) ¿Suma sin degradar el flujo v3? Dónde se gana y dónde se pierde

**Se gana (y es poco más que esto):**
1. **El eje temporal.** El v3 tiene ranking editorial (§3) y calendario (12 momentos) pero **ninguna noción de demanda viva ahora**. Trends aporta tres variables que el flujo no tiene: tráfico absoluto, % de crecimiento y hora de arranque. Permite decidir **cuándo**, no **qué**.
2. **Densidad de la cola larga.** Hoy el flujo ve "lo que publicaron las marcas del universo". Trends añade la demanda que se está moviendo y que la fuente canónica no cubrió esa semana (lanzamiento de un proveedor de fibra, comparación de precios en PE).
3. **Vocabulario de titular.** Las consultas del trend breakdown son literalmente lo que la gente escribió en el buscador: insumo de titular más preciso que cualquier lista de palabras clave.
4. **Mapa de geografías.** La misma tendencia no se busca igual en ES/BR que en US: la señal muestra **dónde** hay demanda, no solo cuánto.

**Se pierde:**
1. **El cruce del punto 2 es el punto de fuga.** Si un tema de Trends puede entrar en la bolsa, el flujo hereda la distribución de arriba (medida hoy: cero solape con ambos universos). Acotado por A1.
2. **§3 sin techo** (A2): "pondera el ranking" sin límite es, en la práctica, dejar que el volumen decida la portada — exactamente lo que la FRASE-VERIFICACION prohíbe.
3. **El titular (A5)**: el riesgo no es el clickbait (ya prohibido), es el **arrastre de la afirmación de popularidad**: "la gente está buscando X" es un dato cierto pero es una afirmación de *popularidad*, no de *veracidad*.
4. **El momento (A4)**: sin tope, la curva reprograma el calendario; una tendencia de 40 minutos desplaza a una pieza mejor.
5. **Contaminación por la puerta de atrás**: no como tema, sino como **palabra clave** en un titular de una pieza legítima — ningún filtro de línea se activa y la línea se ensucia igual.

## 4. (b) Riesgos: cuáles son reales y cómo se acotan

| Riesgo | ¿Real? | Cómo se acota |
|---|---|---|
| Trends mide búsqueda, no lectura | Real y estructural | A1 + A2: la señal nunca crea candidata ni promueve a A; umbrales de (c) |
| Picos efímeros y ruido de masa (deportes, famosos, bolsa) | **Real y el mayor** | Universo como primer filtro (Adenda 3) + calificadores editoriales por marca + persistencia 24 h/48 h + G3 |
| Sesgo por país/idioma | Real | G5 (amplitud) como puerta al nivel "fuerte"; en ES/PE/MX una señal de una sola geografía es "media" |
| Sesgo de popularidad (Trends empuja a la masa) | Real, y el que más puede arrastrar la línea | Techo A2 + G2 (rango dentro del universo) + (d) estratificada por banda de marca |
| Sesgo hacia lo que ya se publica | Real | La señal solo modifica slot y orden; el tema lo sigue decidiendo el flujo v3 |
| Contaminación por el titular | Real | A5: compuertas antes de la consulta; la consulta no afirma popularidad |
| Confirmación propia / causalidad inversa | Real | (d): apareo, bandas, ciego, pre-registro de umbrales |
| Fallo silencioso de lectura | Real y silencioso por construcción | A7 (tres estados) + aserciones (n>0, geo correcta, ventana correcta) + reconciliación mensual (A9) |
| Fragilidad del parseo | Real | Parsear el JSON embebido, no el DOM; guardar snapshot crudo; reparseo sin volver a pedir |
| Coste de atención / ruido en el panel | Real | El bloque son filas, no acciones; sin botones que creen piezas (Adenda 2) |
| Dependencia de una sola herramienta | Real | Si Trends cae, el flujo sigue: A7 + kill-switch |

## 5. (c) Umbral mínimo de señal — cifras (no principios)

Puertas **conjuntivas**. Si una falla, la señal no pesa.

| Puerta | Criterio | TBP | ABP |
|---|---|---|---|
| **G0 Universo** | la consulta (o una de sus consultas relacionadas) matchea marca/línea del universo, con alias y calificadores | obligatorio | obligatorio (marca **o modelo**) |
| **G1 Volumen absoluto** | tráfico en la geografía objetivo, ventana 24 h | **≥ 5.000** búsquedas/24 h | **≥ 2.000** búsquedas/24 h |
| **G2 Rango en el universo** | posición dentro de la lista del universo de la revista para esa geo (24 h) | ≤ **25.ª** | ≤ **15.ª** |
| **G3 Crecimiento** | campo de crecimiento de la carga | **≥ 200 %** | **≥ 200 %** |
| **G4 Persistencia** | presencia en ventana 48 h **y** 24 h (día completo) | idem | idem |
| **G5 Amplitud** | ≥ 2 de 5 geografías con G1+G3 → "fuerte"; 1 geo con tráfico ≥ **50.000** → "fuerte"; 1 geo con < 50.000 → "media" | idem (50.000) | 1 geo con ≥ **25.000** → "fuerte" |
| **G6 Frescura** | leer ≤ **90 min** para el lever de slot; ≤ **6 h** para que la señal pese en §3 | idem | idem |
| **G7 Curva** | el slot solo se mueve si está en la ventana de **4 h** y su tráfico no ha descendido respecto de la lectura anterior | idem | idem |

**Efecto exacto en el flujo:**
- **§3**: promoción **de un escalón (C→B) como máximo**; nunca crea candidata; nunca a A.
- **Slot**: **+1 posición** dentro del mismo momento de los 12 PT; nunca cambia de momento.
- **ABP** (prioridad "no tanto"): por defecto **no promueve en §3**; sube a "fuerte" solo si en esa pasada no hay candidata TBP que cumpla G0–G6. Si el tema es compartido, **TBP va primero**.
- **Umbral de corte**: si en una pasada ≤ 1 de las lecturas pasa G0–G4, esa pasada se registra como "señal no concluyente" (no como negativa).

## 6. (d) Medición sin autoengaño — diseño concreto

**Registro por pieza:** `senal_id` (snapshot + término + geo + tráfico + crecimiento + hora) · `universo_hit` (marca) · `nivel` (fuerte/media/nula) · `efecto` (ninguno / slot+1 / §3 C→B) · `momento` · `formato` · `banda de marca` (T1/T2/T3) · `promocionado` (s/n).
**Reconciliación mensual:** el 100 % de las piezas con `senal_id` debe existir en el snapshot del programa. Una pieza que reclame señal sin registro es **error de flujo**, no "pieza sin resultado".

**Ventana y muestra:** 8 semanas antes de cualquier veredicto; comparación por bloques semanales. **n mínimo: 40 piezas por brazo en cada semana** (si un brazo queda < 40 esa semana, esa semana no cuenta ni a favor ni en contra: no es "sin efecto", es "no hay dato"). Cobertura mínima: ≥ 4 de los 12 momentos por brazo y ≥ 3 bandas de marca.

**Métrica:** primaria = **mediana** de impresiones por pieza a 7 días (no media: una pieza viral la infla); secundaria = guardados + comentarios por pieza; terciaria = clics a la revista. Comparación **apareada**: cada pieza con señal se empareja con 2 sin señal del mismo (revista, momento, formato, banda de marca, semana); se reporta la diferencia mediana de pares.

**Confusores a neutralizar (obligatorios en la plantilla):**
1. **Popularidad de marca/tema** — y el sesgo va en el sentido **contrario** al que se suele suponer: con la evidencia de hoy las piezas con señal tenderán a ser de marcas **menos** populares (cola larga) que las del brazo sin señal. Estratificar por banda (T1 = NVIDIA, Apple, Microsoft, Samsung, AWS, Google, Tesla, Cisco, Intel, IBM, Oracle, Meta; T2 = volumen medio del universo; T3 = cola larga) y comparar **dentro de banda**; para que la señal valga, el efecto tiene que verse en **T2/T3**.
2. **Momento de publicación** — los 12 PT no son equivalentes: comparar dentro del momento o llevarlo como covariable.
3. **Formato** — misma mezcla en ambos brazos (±10 pp); si no, el confusor es el formato.
4. **Semana de calendario** — efectos semanales (CES, IFA, ciclo de resultados): comparar dentro de la misma semana; excluir o marcar semanas con evento externo fuerte.
5. **Deriva del flujo** — fechar todo cambio de flujo (incluidos A1–A9); excluir o analizar aparte las 2 semanas siguientes.
6. **El propio mecanismo** — separar (i) con señal y slot movido, (ii) con señal sin cambio de slot, (iii) sin señal. Si el efecto vive solo en (i), la señal está acertando el **momento**, no el **tema**: otro resultado y otra acción.
7. **Desequilibrio de piezas** — si el periodo tiene más piezas con señal, el brazo "sin señal" se encoge y el agregado engaña: de ahí el mínimo por brazo **semanal**.

**Ciego y pre-registro:** umbrales y reglas de corte escritos **antes** de mirar los datos de la semana 0. Rating cualitativo de calidad editorial (20 piezas por brazo, barajadas y sin etiqueta) hecho por una IA distinta de la que arma el flujo: si las piezas con señal son rated *peores* y aun así rinden mejor, la señal añade algo real; si son rated mejores, la comparación está contaminada → "no concluyente", no "gana".

**Corte (qué hacer con el flujo):**
- **QUEDARSE**: 8 semanas cumplidas, n ≥ 40 por brazo, diferencia mediana apareada **≥ +15 % relativo** (y ≥ +5 % en la secundaria), sostenido en **≥ 3 de las últimas 4 semanas**, y efecto presente **también en banda T2/T3**.
- **BAJAR A ROL CONFIRMATIVO** (ajuste, no cierre): efecto ≥ +15 % solo en banda T1, o efecto solo en el grupo con slot movido, o rating ciego de calidad menor sin ventaja de rendimiento → la señal deja de promover y solo informa.
- **DESCARTAR**: 8 semanas con n ≥ 40 por brazo y efecto **< +5 %**, o cambio de signo en ≥ 3 de las últimas 4 semanas, o **> 30 %** de las piezas con señal eran de nivel "media" (ruido → antes de cerrar el mecanismo, ajustar G1–G5).
- **SIN VEREDICTO**: n < 40 en un brazo, o el proveedor falló en **> 25 %** de las pasadas del mes (fallo operativo: arreglar la lectura antes de juzgar el flujo), o piezas con señal < 15 en el total.

## 7. Confianza: **88/100**

---

# PARTE II — ADENDA 1

## 1. FRASE-VERIFICACION-ADENDA (literal)

> «El programa recolecta y ordena la señal; la noticia la elige la corrida con sus compuertas.»

## 2. Dictamen del diseño del programa: **PASA CON AJUSTES** (P1–P9)

El patrón es correcto (programa determinista sin tokens, la IA donde el programa no puede) y la separación recolectar/elegir es la correcta. Los ajustes corrigen cinco cosas comprobadas hoy en la propia superficie de Trends.

- **P1 — La categoría no se le pide a Trends.** `cat=`, `category=` y `ns=` **no tienen efecto** (mismos 69 registros, mismos títulos). El filtro por línea lo aplica el programa **localmente** y de forma determinista, contra el archivo canónico de universo + tabla de tokens por línea.
- **P2 — La "consulta en alza" no se lee de /explore.** Bloqueado por robots.txt (`Disallow: /explore?`). Sale del **trend breakdown** del payload `ds:0` (array de consultas relacionadas, campo `[9]`) y, para URLs de noticias, del **RSS oficial**.
- **P3 — Mecanismo de lectura: RSS oficial + payload embebido, nunca DOM ni endpoints internos.** El CSV no es usable (404) y `/explore?` no se toca.
- **P4 — Ritmo anti-límite con números** (sección 3): tope por pasada, tope diario, jitter, backoff, kill-switch y estado "no disponible".
- **P5 — Frecuencia.** El programa corre en las 4 pasadas; la regeneración del panel cada 30 min **no pide nada**: lee el snapshot (TTL 20 min).
- **P6 — El programa no verifica.** No abre fuentes primarias, no declara nada "verificado", no elige noticia, no titula, no asigna slot. Emite `nivel` (fuerte/media/nula), `ventana_de_oportunidad` (subiendo/enfriándose/caída) y `vigente_hasta`.
- **P7 — Tres estados, no dos.** `vigente` / `no disponible` (fallo o > 6 h) / `nula`. Nunca se rellena con datos viejos presentados como frescos.
- **P8 — Salida con esquema fijo** (ver Parte III) y bitácora de auditoría: snapshot crudo por lectura + versión del archivo de universo usada.
- **P9 — Cero tokens, cero modelos.** Python puro, determinista, mismo patrón que el Centinela de Sesiones; toda clasificación es diccionario exacto, sin embeddings.

## 3. Mecanismo de lectura programática recomendado + ritmo anti-límite

**Tres capas, sin API y sin romper al proveedor:**

- **Capa A — la señal (por geografía y ventana)**
  `GET https://trends.google.com/trending?geo={US|ES|BR|PE|MX}&hours={4|24|48}`
  Parsear el bloque `AF_initDataCallback({key:'ds:0'…})` del HTML (JSON embebido, no selectores CSS). Campos: `[0]` título · `[2]` geo · `[3]` epoch de arranque · `[6]` tráfico absoluto · `[8]` crecimiento % · `[9]` consultas relacionadas · `[11]` ids de noticias · `[12]` título normalizado.
  Verificado: US 24 h = 69 registros; 4 h = 33; 48 h = 86.
- **Capa B — punteros de verificación (una vez al día)**
  `GET https://trends.google.com/trending/rss?geo={XX}` → top-10 del país con `ht:approx_traffic`, `pubDate` y las noticias (`ht:news_item`: título, URL, fuente, fecha). Acepta `geo`; ignora `cat` y `hours` → sirve como capa de verificación y de señal de primer plano, **no** como capa por categoría.
- **Capa C — auditoría**: snapshot crudo de cada lectura (payload parseado + RSS en bruto) en disco + log de peticiones → reparseo sin volver a pedir, y qué vio el programa queda documentado.

**Ritmo anti-límite (números):**
- 1 conexión, secuencial, **sin paralelismo**; sin reintentos ante 2xx.
- **30–90 s aleatorios** entre peticiones (media ~60 s); **≥ 25 min** entre pasadas.
- Topes: **15 peticiones por pasada**, **55 por día**, **1.600 por mes**.
- Plan: cada pasada lee `hours=4` + `hours=24` de las 5 geografías (10) → 40/día; la **primera pasada** del día añade `hours=48` (5) y el RSS (5) → **50/día**, dentro del tope.
- Caché TTL **20 min** por URL+parámetros; la regeneración de 30 min del panel **no genera peticiones**.
- User-Agent identificable: `CuadernoDeCocina-TrendsSenal/1.0 (+contacto)`.
- **429/503 o challenge**: detener la pasada de inmediato; backoff **5 → 10 → 20 → 40 min**; máximo **2 reintentos por pasada**; si se caen **2 pasadas seguidas**, el día se declara "sin señal" y el panel muestra "no disponible". Un snapshot viejo se muestra **con su hora**, nunca como fresco.
- Aserciones por lectura: registros > 0, geo devuelta = geo pedida, ventana = ventana pedida; si falla, lectura **inválida**, no alimenta nada.
- Nunca pedir `/explore?` (robots.txt); nunca el CSV (404); nunca endpoints internos de la app.

**Salida del programa (esquema fijo):**
`senal_id` · `snapshot_ts` (PT) · `pasada` · `geo` · `termino` · `consultas_relacionadas[]` · `trafico_abs` · `crecimiento_pct` · `estado_curva` · `persistencias_lecturas` · `persistencias_dias` · `geografias_corroboradoras` · `nivel` (fuerte/media/nula) · `dentro_universo` (sí/no) · `universo_hit` (marca o —) · `universo_version` · `vigente_hasta` · `estado` (vigente/no disponible) · `url_trends` · `noticias[]`

## 4. Frontera de decisión programa/corrida

**Lo que está bien puesto:** la línea de fondo del borrador es correcta — el programa recolecta y ordena, la corrida elige, verifica y titula, con compuertas. No la toco.

**Lo que muevo (4 movimientos):**
1. **"Filtrar por categoría/temática" → "ETIQUETAR mecánicamente".** El programa aplica el universo y la línea como **etiqueta determinista** (`dentro_universo`, `universo_hit`, línea candidata), **nunca descarta**. El descarte lo hace la corrida: la línea editorial se juzga con el universo y la línea, no con el volumen.
2. **"Ordenar por señal" → ordenar métricas, no historias.** El programa ordena tráfico, crecimiento, persistencia y número de geografías, y emite `nivel`; **no produce ranking de historias ni sabe qué historias existen** (no ve las piezas).
3. **Muevo una frontera nueva: el programa no verifica y no "confía".** Sale el sustantivo "verificado" de su salida: la confianza la gana la corrida. El programa entrega **tráfico y tendencia**; la corrida entrega **verificación**.
4. **Muevo a la corrida el slot y el titular.** El programa entrega `ventana_de_oportunidad` (curva) y las palabras; **la corrida decide dónde y cómo titular** (12 PT, compuertas CLIC/REENVÍO y foto, línea ética). En consecuencia, el **cruce del punto 2 del borrador no se hace en el programa**: el programa no tiene piezas; el cruce ocurre en la corrida, donde la señal se intersecta con línea y verificación.
5. **Frecuencia:** 4 pasadas del programa; el panel se regenera cada 30 min desde el snapshot. Ni una petición extra.

## 5. Confianza: **92/100**

---

# PARTE III — ADENDA 2

## 1. FRASE-VERIFICACION-ADENDA-2 (literal)

> «La señal vive donde la caza ya mira: un bloque de Tendencias en el panel de prensa, sin superficie nueva.»

## 2. Superficie: **CONFIRMAR EL PANEL** (con requisitos de implementación, que no cambian la superficie)

El panel de prensa es la superficie correcta por cuatro razones verificables en el propio expediente: (1) **la caza ya lo barre en cada pasada** → cero superficie nueva que mantener y cero cambio de comportamiento de rastreo; (2) **se regenera cada 30 min**, que es la cadencia correcta para una señal que se mueve — y como el bloque se refresca desde el snapshot del programa, **esa regeneración no cuesta una sola petición**; (3) **Sergio ya tiene ahí sus vistas de primera mano**: la señal entra donde él ya mira, sin crearle un segundo lugar donde mirar; (4) es **superficie de lectura**, no de acción.

**Por qué no el Centro de Control:** es tablero de métricas y supervisión del flujo. Una tabla de señal ahí se lee como **un objetivo** (invita a optimizar contra el número) y no la barre la caza: es justo el mecanismo de autoengaño que (d) tiene que impedir. Meter la señal en el tablero de KPIs la convierte en meta operativa.
**Por qué no la bandeja de kits:** es superficie de **acción**; un tema en tabla aquí invita a abrir un kit y producir sin pasar compuertas. El panel es lectura; la bandeja es ejecución.

**Requisitos de implementación (no son cambio de superficie):**
- El bloque **no dispara peticiones**: lee el snapshot del programa; si el snapshot tiene > 6 h, el bloque muestra **"no disponible"**, nunca datos viejos como frescos.
- El bloque **es de solo lectura**: sin botones que creen piezas, sin "publicar ahora".
- Cada fila lleva **enlace al origen en Trends** y a las **noticias relacionadas** (fuente de verificación para la corrida).
- Las filas **fuera del universo** se muestran **plegadas y marcadas** (visibilidad de primera mano para Sergio) y **no son candidatas**.
- El bloque muestra la **versión del archivo de universo** usada en esa pasada.

## 3. Columnas mínimas del bloque "Tendencias" — lista final exacta

Las cinco propuestas **no bastan**: falta el estado de curva (para el lever de momento), la etiqueta de universo (Adenda 3) y la persistencia/amplitud (que son puertas del umbral). Y dos de las cinco están mezcladas y deben separarse. **Lista final (8 columnas):**

1. `tema` — Término en alza (texto exacto de Trends) + sus consultas relacionadas cuando las haya.
2. `revista_zona` — Revista (TBP / ABP) + geografía/zona (ES · PT/BR · PE · MX · US).
3. `indice` — Tráfico absoluto (búsquedas/24 h) + **nivel de señal** (fuerte / media / nula) + nº de geografías que corroboran.
4. `curva` — Estado (subiendo / enfriándose / caída) + variación % frente a la lectura anterior + **ventana de vigencia** (hasta qué hora sirve).
5. `persistencia` — Nº de lecturas y nº de días con presencia (ventanas 4 h / 24 h / 48 h).
6. `consultas` — Consultas en alza/relacionadas (texto, hasta 10).
7. `universo` — Etiqueta: dentro / fuera + marca o línea que matchea (o "—").
8. `lectura` — Hora de lectura (PT, con timestamp) + **antigüedad en minutos** + estado (vigente / no disponible).

*(Cada fila, además, enlaza al origen en Trends y a las noticias relacionadas; eso es enlace, no columna.)*

## 4. Confianza: **93/100**

---

# PARTE IV — ADENDA 3

## 1. FRASE-VERIFICACION-ADENDA-3 (literal)

> «La señal solo pesa dentro del universo: marca y línea de cada revista mandan sobre el volumen.»

## 2. Universo de cada revista: **CONFIRMAR CON AJUSTES**

La lista está bien puesta en su arquitectura (universe-gate primero) y la regla es la correcta. Los ajustes son de completitud y de **mecánica de emparejamiento**, no de criterio. Y hay un dato duro que la reinforce: medido hoy, el top general de Trends **no toca ninguno de los dos universos** (US: "michael caine", "haloti ngata", "ftc", "panthers vs buccaneers"; BR: fútbol y política en portugués). El filtro de universo **es** el programa, no un extra: sin él, el flujo lee puro ruido de masa.

**Ajustes (C1–C8):**
- **C1 — Una entrada de universo no es un nombre: es marca + alias + tokens de tema + calificadores.** Las consultas de Trends son frases ("nvidia h100 server", "aruba ap"), no nombres de empresa. Con un diccionario de nombres solos el clasificador **no dispara** ⇒ las consultas en alza quedan como insumo de titular, que es la mitad del valor. Cada marca necesita su **mapa de temas/productos** (el que ya usan las fuentes de la casa).
- **C2 — Alias e historia corporativa: las dos claves, siempre.** *Pure Storage* **y** *Everpure* (renombre efectivo 23-feb-2026: desde ahí las consultas ya usan "Everpure"); *HPE* + *HPE Aruba Networking* + *Juniper* (y "Aruba" suelto); *Cisco* + *Meraki*; *AWS* + *Amazon Web Services*; *xAI* + *Grok*; *Mistral AI* + *Mistral*; *Stellantis* + *Jeep/Chrysler/Dodge/Ram/FIAT/Alfa Romeo*; *Mercedes-Benz* + *Mercedes-AMG* + *Mercedes-Benz Vans*; *LG* + *LG Energy Solution*.
- **C3 — Calificadores editoriales por marca (filtro de masa).** El nombre solo deja entrar el ruido de masa (accidentes, bolsa, famosos). Cada entrada lleva su lista de contexto: TBP — `earnings`, `chip`, `GPU`, `datacenter`, `partnership`, `launch`, `price`, `revenue`, `supply`, `roadmap`; ABP — `modelo`, `entrega`, `fábrica`, `precio`, `autonomía`, `homologación`, `europe`, `robotaxi`, `flota`. Sin calificador, Tesla/Meta/Apple/Samsung convierten cada rumor de bolsa en candidata de línea.
- **C4 — Marcas compartidas y desempate determinista.** *Tesla* (TBP+ABP), *VW Group* (Volkswagen, Audi, Porsche, SEAT/Cupra, Škoda, Bentley, Lamborghini), *Volvo*/*Polestar*/*Lotus*, *Stellantis*, *BMW*/*Mercedes*, y los chips/fábricas de IA que ambos tocan. Regla: **TBP primero**; ABP entra solo si TBP no tiene candidata que cumpla G0–G6 en esa pasada. Y la misma consulta **no cuenta como dos geografías** para la puerta de amplitud.
- **C5 — Universo versionado.** Archivo canónico con **versión + fecha + fuente**; el panel muestra la versión usada; los cambios se registran porque son confusor en la revisión semanal ((d)).
- **C6 — El universo también tiene sub-diccionario de modelos (ABP).** La demanda de lanzamiento vive en el nombre del modelo ("Fiat Grande Panda", "Kia EV3"): sin ese sub-diccionario, G0 falla justo en el caso de uso para el que ABP usa la señal.
- **C7 — Prioridad de ABP por defecto.** "No tanto" se traduce en parámetro, no en intención: ABP arranca en **señal media** y solo es "fuerte" si no hay candidata TBP en esa pasada.
- **C8 — Cobertura del bloque:** las filas fuera de universo se ven (plegadas) para la vista de primera mano de Sergio, marcadas y **no candidatas**.

**Altas — The Buyer's Pulse** (todas con criterio de inclusión: marca con fuente directa en la biblioteca de la casa + demanda de búsqueda material en ES/PT-BR/PE/MX/US; **confirmation contra la biblioteca antes de entrar**):
- **Memoria y computación:** **SK Hynix** (falta siendo que Micron y Samsung sí están: inconsistencia interna evidente), **TSMC, UMC, GlobalFoundries, Samsung Foundry**, **Marvell, Altera, Rambus, Arm**.
- **IA server y cadena de suministro:** **Foxconn/Hon Hai, Quanta, Wistron, Compal, Inventec** (la línea "infraestructura TI" de la casa va a estar incompleta sin la cadena de ODM).
- **Red y centro de datos:** **Arista, Nokia, Ericsson, Extreme Networks, Motorola Solutions, Ciena** (Cisco/HPE/Fortinet/Palo Alto ya están; falta el otro lado de la red).
- **Pasivo de datacenter:** **Corning, Amphenol, CommScope, Belden, Legrand, Eaton** (fiber y cableado son de alto volumen en ES/MX).
- **Software y plataforma** (la lista está casi toda en hardware; la línea dice "empresas tecnológicas"): **SAP, ServiceNow, Salesforce, Workday, Adobe, Snowflake, MongoDB, Elastic, Datadog, Confluent, Okta, Zscaler, CrowdStrike, Nutanix, Veeam, Zoho, Freshworks**.
- **Servicios:** **Accenture, Capgemini, Infosys, Wipro, TCS, Cognizant, Globant, EPAM**.
- **Fintech / comercio digital / movilidad de apps** (las marcas tecnológicas más buscadas en la zona): **Mercado Libre, Nubank, Shopify, Adyen, Stripe, Klarna, PayPal, dLocal, Nuvei, Sea/Shopee, Grab, Rappi, iFood, Odoo, VTEX**.
- **Consumo** (la línea nombra explícitamente "tecnología de consumo de esas mismas marcas"): **LG, Sony, Panasonic, Philips, Bosch, Siemens, ABB, Rockwell, Epson, Canon, Brother, Zebra Technologies, Honeywell, Emerson, Acer, MSI, Gigabyte, Huawei, Xiaomi, Oppo, Honor, Transsion (Tecno/Infinix), ZTE**.
- **EDA/IP e instrumentación:** **Synopsys, Cadence, Keysight, Rohde & Schwarz**.

**Altas — Auto Buyer's Pulse** (mismas condiciones de entrada):
- **Volkswagen** (y su grupo: SEAT/Cupra, Škoda) — **la inconsistencia más visible**: están Audi, Porsche, Bentley y Lamborghini, y falta la casa matriz.
- **Hyundai y Kia** (generalistas de enorme volumen en ES/PT/PE/MX).
- **Renault** (y **Peugeot, Citroën, Opel/Vauxhall, Dacia**).
- **BYD** (el mayor crecimiento de EV en ES y LATAM).
- **NIO, XPeng, Li Auto, Zeekr, Geely, MG, Chery/Omoda/JAC/BAIC** (EV y marcas chinas con demanda de búsqueda en la zona).
- **Rivian, Genesis, Infiniti, Acura, Alpine, Aston Martin, Pontiac/Buick/GMC, Alfa Romeo, Fiat/Abarth, Dacia** (completan premium, generalistas y sport).
- **Camiones y comerciales** — *depende de si "industria automotriz" los cubre*: **Iveco, Scania/MAN, Volvo Trucks, DAF, Paccar, Freightliner, Renault Trucks, Hino**.
- **Motocicletas** — *depende de si la línea las cubre*: **Ducati, Harley-Davidson, Indian, BMW Motorrad, Yamaha, KTM, Piaggio, Royal Enfield**.
- **Modelos**: sub-diccionario de lanzamientos (C6).

**Lo que sobra o hay que reclasificar:** no sobra ninguna marca de las dos listas; lo que hay que **reclasificar** es *Tesla* y *SpaceX* dentro de TBP (compartidas con ABP y con ruido de masa: C3 y C4), y *Pure Storage/Everpure* (que exige las dos claves: C2). Y **la pregunta que el board debe responder**: la línea de ABP, ¿incluye comerciales y motos? De eso depende cerrar las dos últimas listas.

## 3. Confianza: **82/100**

*(Residual en la completitud del universo: no puedo verificar la biblioteca canónica de fuentes de la casa desde el expediente; las altas quedan condicionadas a confirmación contra esa biblioteca. Los ajustes C1–C8 no dependen de ella.)*

---

## Cierre — qué decide el board hoy

1. **Se aprueba el flujo v1 con A1–A9** (umbrales de (c), medición de (d)).
2. **Se aprueba el diseño del programa con P1–P9**, con el mecanismo verificado en la propia superficie de Trends y el ritmo anti-límite con números.
3. **Se confirma el panel de prensa** como superficie, con 8 columnas exactas y sin superficie nueva.
4. **Se confirma el universo con ajustes**: C1–C8 + altas TBP/ABP, condicionado a confirmar contra la biblioteca de fuentes.
5. **Dos decisiones que le tocan a Sergio**: (i) si la línea de ABP cubre comerciales y motos; (ii) qué se hace con el primer día de datos: empezar la línea base el 2026-12-02 para tener las 8 semanas antes del primer veredicto (no antes).
6. **Un aviso honesto**: la API oficial sigue en alfa cerrada y la superficie web tiene tres trampas verificadas hoy — el parámetro de categoría que no filtra, el `/explore` bloqueado por robots.txt y el CSV que da 404. El diseño de P1–P3 está construido sobre lo que hoy sí responde, no sobre lo que debería responder.
