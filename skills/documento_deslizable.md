# Documento deslizable — producción del formato (plantilla v8)

Produce cualquier documento deslizable de la casa — documento de LinkedIn / PDF carrusel que se hojea lámina a lámina en el feed — con la plantilla v8 y el flujo completo: hechos verificados, titular, foto, construcción, autochequeo sobre el render, auditoría independiente bloqueante y entrega con nombre nuevo por versión. Úsala al PRODUCIR este formato — p. ej. «haz el documento deslizable de esta noticia» o «haz el reportaje en deslizable». NO usar para imágenes sueltas o posts con una sola foto, ni para PDF de texto plano (informe, resumen: rigen `documents` y `estetica_de_la_casa`), ni para la apariencia de Pyme IO, que está congelada.

## La regla

**Sergio, 2026-11-29 (chat de LinkedIn): «deja la plantilla como skill de producción de este formato».** Todo documento deslizable se produce con esta skill: la plantilla v8 de `estetica_de_la_casa` — que sigue siendo la autoridad estética y se cita, no se reimprime — más las enmiendas del 2026-11-29 en la noche, y ningún deslizable sale sin auditoría independiente con paquete completo.

## El formato (datos)

- Lámina **1080×1350**, salida en **PDF** (una lámina por página).
- Pieza de noticia: **8–12 láminas**.
- Reportaje largo: escala según la lectura ordenada — precedente Haas (2026-11-29): **18 láminas, ~3.000 palabras, 15–20 minutos de lectura**, cuando Sergio ordena esa extensión.
- Estructura fija: portada → apoyo que abre la lámina 2 → desarrollo con láminas de dato → **penúltima = resumen guardable** → **última = un solo CTA + créditos**.

## La plantilla v8, aplicada (autoridad: `estetica_de_la_casa`)

- Foto real a **fondo completo e integrada** (recorte, máscara, fondo con capas o collage — nunca «foto rectángulo arriba + texto abajo»); fondo continuo entre láminas cuando la pieza lo permite.
- **Portada = SOLO el titular:** Oswald con mezcla de pesos, palabra-anzuelo en Oswald 700 y acento `#03BFB5` sólido, kicker con su filete, titular grande y repartido sin hueco vacío abajo, sin panel ni línea de apoyo.
- Láminas de dato: la **cifra gigante** es el elemento gráfico, + una línea de contexto + fuente pequeña.
- Láminas interiores: texto sobre **vidrio esmerilado combinado** (ver reglas duras) o directo sobre el velo, sin borde blanco ni contorno marcado.
- Cierre de cada lámina: «DESLIZA» (localizado) + chevrones en acento + número + línea de progreso, integrado sobre el velo inferior.
- **Pastilla oficial** de `firma_sello.py`, pequeña, arriba a la izquierda; la noticia es la protagonista.
- Paleta, tipografía (Oswald + Inter), prueba del sello y compuerta de salida: las de `estetica_de_la_casa`, que se lee íntegra en cada producción.

## Reglas duras (enmiendas de Sergio, 2026-11-29, noche — bloqueantes)

1. **Velos siempre difuminados:** degradados largos y suaves, sin borde ni línea visible. Una **franja dura** sobre la foto es defecto bloqueante.
2. **El protagonista nunca tapado:** la persona va entera, con el rostro íntegro, en la **zona más clara** de la lámina; ningún velo ni panel la cubre; el titular se acomoda en la zona opuesta.
3. **Texto siempre sólido y nítido:** color pleno, nunca translúcido ni en degradado; cuerpo en **Inter-700 dibujado sobre la imagen ya aplanada (RGB)** — nunca texto fino sobre vidrio translúcido (eso era lo que se leía «transparente»).
4. **Vidrios combinados:** petróleo, gris y blanco esmerilado conviven dentro de la misma pieza y, donde la composición lo permita, de la misma lámina; los efectos también se combinan en capas (velos difuminados + red de nodos + círculos translúcidos + bokeh). Blanco sólido sobre petróleo/gris oscuro; petróleo/grafito sólido sobre vidrio claro.
5. **Ninguna lámina de contenido describe su foto ni imprime la ficha de producción:** nada de crédito, licencia ni «foto de archivo» dentro de una lámina de contenido; el pie de foto es narrativa editorial sobre la historia. Los créditos viven en el kit interno y, en lo público, solo en la lámina final de créditos, como lista discreta.
6. **La vara es el perfil de referencia** de `estetica_de_la_casa` (los 9 ejemplos de Sergio: TD SYNNEX ×6, Alumni Ventures ×2, EKOS ×1): mínimo 3 capas de profundidad, el fondo trabaja, tipografía con mezcla de pesos. La auditoría interna NO sustituye la vara visual de Sergio.

## Pasos de producción

1. **Hechos verificados primero:** ninguna cifra, fecha ni atribución entra sin su fuente contrastada; lo no verificado no se escribe como hecho.
2. **Titular:** criterios TITULAR de `articulo_excelente`, con **lectura en frío** en pasada separada y antes de leer el texto (TITULAR-04); si un elemento exige el artículo para entenderse, se rehace.
3. **Fotos:** reales, con licencia clara, **Paso 0 con evidencia en el kit** (compuerta de foto de `deliverable_spec_gate` + Prompt Maestro de Foto); **prohibido reutilizar** una foto ya usada en otra noticia; la foto **narra** la noticia (criterios FOTO de `articulo_excelente`); sin foto pública válida, Plan B declarado en el kit — nunca una foto que finja ser lo que no es.
4. **Texto interior:** criterios TEXTO de `articulo_excelente`; toda sigla y término técnico explicado en su primera aparición (TEXTO-17); una idea por lámina.
5. **Construcción:** con las herramientas de diseño/generación de la casa sobre la foto real; **si la herramienta no alcanza el nivel del perfil de referencia, se cambia de herramienta — no se baja la vara** (orden de Sergio, 2026-11-29).
6. **Autochequeo sobre los renders** (nunca sobre el código): cada lámina a tamaño completo contra la plantilla, las reglas duras y la compuerta de salida de `estetica_de_la_casa`, incluida la prueba anti-PPT; todo defecto visible se corrige antes de auditar — prohibido racionalizarlo.
7. **Auditoría independiente, bloqueante:** paquete completo según `contexto_completo_al_juez` (skills rectoras íntegras leídas de disco, la pieza exacta, los hechos verificados, el contexto y las órdenes vigentes, el historial de rondas) y juicio bajo `arbitro_universal` — juez que no produjo la pieza, veredictos por criterio, **tope de 3 rondas**; si no pasa, no sale, y agotadas las rondas se escala a Sergio con la causa.
8. **Entrega:** `deliverable_spec_gate` sobre el archivo exacto que Sergio abrirá + `entrega_unica_sin_duplicados` (una entrega visible por encargo); **nombre de archivo nuevo por versión** — nunca se sobrescribe el nombre de una versión ya entregada.

## Idiomas

- Cada idioma es una **producción completa propia**: traducción editorial, no literal — los titulares se reescriben para que lean nativos y pasen su propia lectura en frío.
- Hechos, cifras, fechas, nombres y atribuciones se trasladan **exactos**; las cadenas de interfaz se localizan (DESLIZA / SWIPE / y su equivalente).
- Cada versión se entrega por separado; **nunca** varias versiones encadenadas en una sola publicación.

## Precedentes

- **Falla 19 (2026-11-29):** la muestra v3 del deslizable de Claude pasó una «auditoría» 8/8 con la cara de la protagonista cortada, porque el productor improvisó los criterios y el juez racionalizó el defecto — de ahí: rúbrica siempre de las skills leídas de disco y paquete completo al juez.
- **Muestra v6 (2026-11-29):** pasó la auditoría interna y Sergio la rechazó («Está malísimo») por verse como PPT frente a sus ejemplos — la vara de Sergio manda sobre el dictamen interno.
- **Haas v1 → v2 (2026-11-29):** Sergio rechazó la v1 por la franja verde dura que partía al protagonista, una lámina que describía su foto con la ficha de producción impresa y las letras transparentes en todo el documento; la v2 aplicó las enmiendas y es la referencia construida de esta plantilla (script `build-documento-haas.py`, en `~/workspace/your_files/haas-reportaje/`).

## Límites

- No reemplaza a `estetica_de_la_casa` (autoridad estética), `articulo_excelente` (rúbrica editorial de titular, foto y texto), `arbitro_universal` (régimen de auditoría), `contexto_completo_al_juez` (paquete) ni `deliverable_spec_gate` (compuerta de entrega): los aplica y los cita.
- Produce el documento; **publicarlo** rige por el flujo y la autorización del canal correspondiente, no por esta skill.
- No cubre otros formatos de la casa (post con foto, carrusel de imágenes sin PDF, video): cada uno rige por su flujo.
