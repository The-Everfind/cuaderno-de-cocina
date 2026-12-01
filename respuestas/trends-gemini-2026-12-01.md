# Respuesta del board — Gemini — Consulta Google Trends 2026-12-01
Fuente: https://gemini.google.com/app/f6c4a47e43b69cf7

Expediente principal: Flujo de búsqueda con Google Trends

FRASE-VERIFICACION: «La señal no manda: Trends pondera entre verificadas, nunca sustituye la verificación ni la línea editorial.»

Dictamen: PASA CON AJUSTES

Motivos: La premisa central del borrador v1 es sólida porque subordina Google Trends a la verificación contra fuente primaria y a las compuertas del flujo v3. Sin embargo, tal como está redactado, presenta seis fallas operativas que degradarían la precisión editorial o falsearían la evaluación de impacto:

Ajuste 1 (Orden de filtrado): Invertir la dependencia de categorías de Google Trends (como cat. 20). El primer filtro debe ser el diccionario de marcas y alias del universo de cada revista (Adenda 3), no la taxonomía de Google, que mezcla consumo masivo, soporte técnico y entretenimiento.

Ajuste 2 (Umbrales escalados por mercado): Eliminar un umbral único para las cinco geografías. Un pico en Perú no tiene la misma escala de volumen que uno en Estados Unidos o Brasil.

Ajuste 3 (Regla de no penalización B2B): Establecer que la ausencia de señal en Trends nunca resta puntos en el ranking §3. La señal solo actúa como bonificación acotada o desempate positivo; de lo contrario, invisibiliza noticias de infraestructura empresarial frente a marcas de consumo.

Ajuste 4 (Límite léxico en titulares): Usar las rising queries (consultas en alza) únicamente como insumo cuando coincidan con el idioma de la zona destino y el hecho técnico verificado. Prohibido forzar traducciones literales del inglés o términos ambiguos en el titular.

Ajuste 5 (Expiración estricta de la señal): Fijar una caducidad dura en horas y por pendiente de curva para evitar que la caza persiga picos ya muertos.

Ajuste 6 (Diseño estadístico de la medición): Sustituir la comparación cruda semanal por un periodo mínimo de muestra con estratificación por tier de marca, revista y franja horaria.

Respuestas (a), (b), (c) y (d)

(a) Impacto sobre el flujo v3: dónde se gana y dónde se pierde

La señal de Trends suma sin degradar el flujo v3 únicamente si opera como capa de priorización y timing sobre candidatas ya filtradas por universo y fuente primaria.

Dónde se gana:
- Sincronización de ventana (timing): permite asignar los 12 momentos PT a noticias verificadas cuya demanda está subiendo en ese tramo horario.
- Desempate objetivo en §3: resuelve empates entre dos piezas con similar peso de fuente primaria y cifra/conflicto.
- Léxico real de audiencia: las rising queries revelan el nombre exacto de producto, falla o modelo con el que el lector busca el tema.

Dónde se puede perder:
- Deriva hacia consumo masivo (B2C): marcas como Apple, OpenAI, Tesla o Samsung dominan Trending Now; marcas B2B como HPE, NetApp, Vertiv o Schneider Electric casi nunca aparecen ahí. Si Trends pesa demasiado, The Buyer's Pulse perderá su foco de infraestructura empresarial.
- Reacción tardía: cuando un tema entra a Trending Now ya circuló en prensa primaria; depender de él como disparador principal reduce la ventaja de primicia.
- Costo cognitivo en la caza: revisar temas virales sin hecho verificable consume tiempo operativo.

(b) Riesgos reales y cómo acotarlos (aplicando la regla de universo de Adenda 3)

El universo de marcas elimina el ruido ajeno (política general, farándula, deportes sin marca), pero deja cuatro riesgos activos:
- Búsqueda no equivale a lectura profesional (real): muchos picos en marcas del universo corresponden a caídas de servicio (outages), fallas de inicio de sesión, atención al cliente o volatilidad bursátil sin hecho tecnológico. Acotación: lista negativa determinista (down, login, soporte, cupón, oferta, acción hoy) y compuerta obligatoria de hecho verificable en fuente primaria.
- Homónimos y cruces deportivos/políticos (real): "Ferrari" y "McLaren" disparan picos cada fin de semana de Fórmula 1; "Oracle" aparece por patrocinios deportivos; "Meta" y "Apple" cruzan con términos comunes; "Tesla" sube por declaraciones políticas sin anuncio de producto. Acotación: adjuntar el titular de contexto del feed para desambiguar y excluir competencias deportivas sin vínculo con modelos de calle.
- Sesgo geográfico y de idioma (real): Estados Unidos y Brasil concentran volúmenes absolutos muy superiores; una señal con relevancia local contamina las zonas hispanohablantes, y exigir volúmenes de US en Perú dejaría a Perú sin señales. Acotación: umbrales escalados por tier de país y aplicación de percentiles locales (fuerza de la señal relativa dentro de su país de detección, nunca volumen absoluto comparado entre países).
- Falso silencio en B2B (real y crítico): la infraestructura empresarial tiene búsquedas de nicho que rara vez aparecen en Trending Now. Acotación: la ausencia de señal nunca penaliza; la señal solo bonifica (Ajuste 3).

(c) Umbral mínimo de señal (cifras concretas)

Para que una candidata reciba peso en el ranking §3 debe cumplir todas estas condiciones:
- Compuerta 0 (Universo): Coincidencia exacta con marca canónica o alias de producto de Adenda 3, libre de stopwords de ruido.
- Volumen (banda Trending Now): Tier 1 (US, BR): ≥ 5.000+ (≥ 2.000+ si es modelo/chip técnico sin ambigüedad). Tier 2 (MX, ES): ≥ 2.000+ (≥ 1.000+ técnico). Tier 3 (PE): ≥ 500+ (≥ 200+ técnico).
- Consultas en alza (Explorar): Crecimiento ≥ +150% o etiqueta Breakout (> +5.000%) en las últimas 24 h.
- Persistencia de curva: Mínimo 2 lecturas consecutivas con estado activo y pendiente positiva o estable, o 1 lectura inicial con volumen ≥ 3× el umbral del tier.
- Geografías: ≥ 1 geografía para priorizar en el slot de esa misma zona; ≥ 2 geografías (ej. US + ES/MX/PE/BR) para priorización transversal multi-zona.
- Ventana de vigencia: 0 a 12 horas desde la primera detección (máximo 18 horas en lanzamientos o eventos de varios días). Pasada esa ventana, la señal expira y no pondera.
- Tope de peso en §3: Desempate entre candidatas equivalentes o bonificación fija máxima de +15% del puntaje total. Nunca sustituye verificación ni eleva una pieza no verificada.

(d) Diseño de medición sin autoengaño

Una revisión semanal cruda induce a error por dos causas: muestra insuficiente y sesgo de notoriedad (las piezas con señal tienden a ser de marcas famosas, que ya rinden más).

Muestra mínima para decidir: no decidir al cierre de la semana 1. Exigir 4 semanas completas y al menos 40 piezas por brazo (40 con señal, 40 sin señal) antes de cualquier veredicto. Si no se alcanza, ampliar el periodo hasta completar la muestra; nunca decidir con menos.

Control de variables de confusión (estratificación): comparar únicamente dentro del mismo estrato definido por (revista × tier de marca × franja horaria PT × formato de pieza). Nunca comparar una pieza TBP de NVIDIA a las 10:00 PT con una pieza ABP de Mini a las 02:00 PT.

Métricas primarias: usar la mediana (no el promedio, para neutralizar valores atípicos virales) de impresiones a 7 días y de interacciones por impresión (engagement rate) en LinkedIn. Métrica secundaria: guardados/compartidos por impresión.

Criterio de corte:
- Se queda: mediana de impresiones a 7 días ≥ +20% frente a su mismo estrato sin señal, sin caída > 10% en engagement rate, sostenido en 2 periodos de 4 semanas.
- Se recalibra (4 semanas extra): mejora entre +5% y +19%, o subida de impresiones con caída de interacciones (señal que atrae clic pero no lectura).
- Se descarta: mejora < +5% tras completar la muestra mínima, o evidencia de desplazamiento de cobertura (la señal desplaza temas B2B de fondo por temas B2C virales).

Adenda 1: Objetivo y diseño del programa

FRASE-VERIFICACION-ADENDA: «El programa recolecta y ordena la señal; la noticia la elige la corrida con sus compuertas.»

Dictamen del diseño del programa: PASA CON AJUSTES

Motivos: La arquitectura determinista en Python sin consumo de tokens es la decisión correcta. Los ajustes son de implementación, no de concepto:

Ajuste 1 (Prohibir pytrends): El repositorio de pytrends fue archivado en abril de 2025 y sus endpoints de tendencias diarias devuelven HTTP 404, mientras que sus endpoints de interés por hora exigen un token NID de sesión de Google que caduca. Usarlo introduce fragilidad y dependencia de un proyecto muerto.

Ajuste 2 (Recolección en dos capas): Separar descubrimiento (feed RSS público de Trending Now) de enriquecimiento (rising queries). El RSS es estable, gratuito y sin cookies; el enriquecimiento es opcional y degradable.

Ajuste 3 (Resolver contradicción de frecuencia con Adenda 2): Adenda 1 fija la frecuencia en las 4 pasadas de caza (02:00, 05:30, 10:00, 15:30 PT), pero Adenda 2 regenera el panel cada 30 minutos. Definir: el programa recolecta en las 4 pasadas; el panel muestra la última tabla válida con su hora de lectura y estado, sin re-recolectar entre pasadas.

Ajuste 4 (Presupuesto asimétrico TBP/ABP): Asignar ~80% del cupo de enriquecimiento de rising queries a TBP y ~20% a ABP, reflejando la prioridad declarada por Sergio.

Mecanismo de lectura programática y parámetros anti-límite

Capa 1 — Descubrimiento (estable, sin cookies, 0 riesgo de 429): Python puro (httpx o requests + xml.etree.ElementTree) leyendo el feed RSS oficial y público de Trending Now: https://trends.google.com/trending/rss?geo={GEO} para US, BR, MX, ES y PE (verificado activo con HTTP 200 en noviembre de 2026). Son solo 5 peticiones por pasada (20 al día). Entrega título, volumen aproximado (ht:approx_traffic), hora de inicio (pubDate) y titulares de noticias asociadas (ht:news_item).

Capa 2 — Enriquecimiento de rising queries (quirúrgico y degradable): Solo para los temas que pasen el filtro de universo y el umbral de volumen de Capa 1 (máximo 8 temas por pasada), consultar el endpoint interno de Explorar con el token NID visitando https://trends.google.com/ (o librería comunitaria mantenida como trendspy). Si Google devuelve 429 o cambia el endpoint interno, el programa degrada limpiamente: conserva íntegramente la Capa 1 y marca las rising queries como "no disponibles" sin abortar la pasada.

Parámetros concretos de ritmo anti-límite:
- Concurrencia: estrictamente secuencial (1 hilo, 0 peticiones en paralelo).
- Tamaño de lote: Capa 1 = 1 lote de 5 geografías; Capa 2 = máximo 8 temas por pasada (1 petición por tema).
- Pausa entre peticiones: 4 a 8 segundos (aleatorio uniforme) en Capa 1; 12 a 20 segundos (aleatorio uniforme) en Capa 2.
- Pausa entre capas: 45 a 60 segundos antes de iniciar Capa 2.
- Timeouts: 5 s de conexión, 15 s de lectura.
- Parada dura ante HTTP 429 / 403 / CAPTCHA: 0 reintentos en ráfaga. Activar circuit breaker inmediato: anotar estado DEGRADADO_429 en la tabla y aplicar cooldown mínimo de 60 minutos (esperar a la siguiente pasada programada).
- Reintentos en errores de red o HTTP 5xx: máximo 1 reintento tras 30 s; si persiste, omitir esa geografía o tema y continuar con el resto.

Juicio sobre la frontera de decisión programa / corrida

La frontera general del borrador está bien ubicada, pero requiere dos correcciones precisas para evitar que el programa tome decisiones editoriales encubiertas:
- Quitar al programa el descarte ciego por categoría de Google: las categorías de Trends fallan con frecuencia (un lanzamiento de NVIDIA puede aparecer en "Entretenimiento"). El programa filtra por universo de marcas y alias, no por categoría; la categoría es solo metadato informativo.
- Dejar la desambiguación de homónimos a la corrida, no al programa: si una marca es ambigua ("Apple", "Meta", "Oracle"), el programa no la descarta ni la acepta: la marca como ambigua = sí y adjuntar el titular de referencia (ht:news_item) del RSS para que la corrida IA resuelva en segundos si corresponde a la línea editorial. Todo lo demás (recolectar, ordenar por volumen, registrar hora) queda en el programa.

Adenda 2: Punto de integración en el panel de prensa

FRASE-VERIFICACION-ADENDA-2: «La señal vive donde la caza ya mira: un bloque de Tendencias en el panel de prensa, sin superficie nueva.»

Dictamen de superficie: PANEL CON AJUSTES

Motivos: El panel de prensa es la superficie correcta porque las cazas ya lo barren en cada pasada; mantener una superficie separada fragmentaría la atención. Los ajustes son de diseño, no de ubicación:
- Desacoplar lectura de escritura: el bloque de Tendencias se renderiza en cada regeneración de 30 minutos con la última tabla válida, pero la recolección solo ocurre en las 4 pasadas. La hora de lectura del caché debe ser visible.
- Separación por revista y estado del recolector: dividir visualmente el bloque en sub-tablas TBP y ABP (con tope de 10–15 filas activas cada una) e incluir una línea de cabecera con el estado de la última recolección (OK / DEGRADADO_429) y su hora PT.
- Poda automática de señales vencidas: ocultar del panel principal toda fila con más de 18 horas o estado EXPIRADA para mantener el barrido limpio.

Lista final exacta de columnas mínimas del bloque «Tendencias» (9 columnas):
1. tema_en_alza (término principal detectado en Google Trends)
2. revista (TBP o ABP)
3. geografia (US, BR, MX, ES, PE o lista si multi-geo)
4. marca_universo (marca canónica de Adenda 3 que activó el filtro; con indicador de ambigüedad si aplica)
5. volumen_fuerza (banda de tráfico aproximado, ej. 5000+, y nivel frente al umbral del tier: ALTO / MEDIO)
6. estado_curva (NUEVA, SUBIENDO, ESTABLE o CAYENDO + horas transcurridas desde el inicio del pico)
7. consultas_en_alza (hasta 3–5 rising queries asociadas; vacío si solo corrió Capa 1)
8. contexto_titular (1 titular corto tomado de ht:news_item del RSS para desambiguar el motivo del pico en un vistazo)
9. hora_lectura_pt (timestamp exacto en PT de la última recolección real del caché)

Adenda 3: Universo de marcas de cada revista

FRASE-VERIFICACION-ADENDA-3: «La señal solo pesa dentro del universo: marca y línea de cada revista mandan sobre el volumen.»

Dictamen The Buyer's Pulse (TBP): CONFIRMAR CON AJUSTES

La base de infraestructura TI, silicio, nube e IA está muy bien cubierta, pero requiere ajustes concretos:

Marcas que faltan (agregar):
- TSMC y ASML: son el cuello de botella físico de toda la cadena de semiconductores e IA; sus picos en Trends anticipan movimientos de NVIDIA, AMD e Intel.
- CrowdStrike y Cloudflare: referentes de ciberseguridad e infraestructura de borde con alta frecuencia de noticias y picos de búsqueda profesionales.
- Arista Networks y Red Hat: actores centrales en redes de centros de datos y software empresarial de IA.
- DeepSeek (y Qwen/Alibaba Cloud): generan picos recurrentes en 2025–2026 con impacto directo en costos de inferencia y en la narrativa de IA abierta.

Regla de frontera editorial (ajustar alcance, no eliminar):
- Tesla: en TBP solo pesa si el pico trata de IA, supercómputo o robótica (Dojo, Optimus, FSD/xAI). Todo lo demás (ventas, precios, recalls) pertenece a ABP.
- SpaceX: en TBP solo pesa por conectividad satelital e infraestructura de telecomunicaciones (Starlink). Lanzamientos como noticia aeroespacial general no entran.

Capa técnica obligatoria (alias de producto): el diccionario del programa debe mapear productos que el lector busca por nombre de producto, no de empresa (ChatGPT → OpenAI, Claude → Anthropic, Gemini → Google, Grok → xAI, Azure / Copilot → Microsoft, Blackwell / Rubin → NVIDIA, ProLiant / GreenLake → HPE, Starlink → SpaceX). Sin estos alias se pierde más de la mitad de las señales útiles.

Dictamen Auto Buyer's Pulse (ABP): CONFIRMAR CON AJUSTES

La cobertura de deportivos y lujo europeo es fuerte, pero tiene vacíos críticos en eléctricos y marcas generalistas de alto volumen:

Marcas que faltan (agregar):
- BYD (y principales marcas EV chinas con tracción masiva en LatAm/ES/BR: MG, Geely/Zeekr, Chery): omitirlas deja fuera el segmento de mayor crecimiento en búsquedas de las zonas de la revista.
- Hyundai, Kia y Genesis: ausentes por completo pese a liderar búsquedas en vehículos eléctricos, híbridos y deportivos accesibles en MX y US.
- Volkswagen y Subaru: pilares de volumen y búsquedas reales en ES, BR, MX y US.
- Rivian y Lexus: Rivian completa el bloque EV estadounidense junto a Tesla, Lucid y Polestar; Lexus cubre el lujo japonés ausente.

Despliegue obligatorio de Stellantis: el diccionario del programa no puede buscar solo "Stellantis"; debe desplegar sus marcas operativas (Jeep, Dodge, Chrysler, Peugeot, Citroën, Opel, Fiat, Alfa Romeo, Maserati, Ram) porque el lector busca por marca, no por grupo.

Regla de frontera y ruido: separar Tesla (en ABP solo autos, lanzamientos, autonomía, precios, recalls) de su vertiente de IA/robot (que es TBP); excluir picos de Fórmula 1 sin modelo de calle implicado.

Confianza por parte (0-100)
- Expediente principal (flujo v1 y preguntas a–d): 88 / 100
- Adenda 1 (diseño del programa, lectura programática y frontera): 85 / 100
- Adenda 2 (integración en panel de prensa y columnas): 92 / 100
- Adenda 3 (universo de marcas TBP y ABP): 90 / 100
