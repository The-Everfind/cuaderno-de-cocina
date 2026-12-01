# Estética de la casa — el sello reconocible de The Buyer's Pulse

Fija el acabado visual de TODA pieza de la casa — documentos, PDF, láminas, paneles, páginas, infografías — para que se vea profesional y se reconozca como nuestra sin mirar el logo: fondos, paneles flotantes, vidrio esmerilado petróleo, textos siempre sólidos, tipografía de las revistas, paleta cerrada y la pastilla oficial. Úsala al construir o auditar cualquier pieza visual o documento — p. ej. «haz el documento deslizable» o «prepara el PDF». NO usar para decidir contenido editorial (titular, foto y texto los rigen sus skills propias) ni para la apariencia de Pyme IO, que está congelada por orden de Sergio.

Creada por orden de Sergio (2026-11-29, chat de LinkedIn): «haz un skill con los detalles estéticos… el producto terminado tiene que verse profesional, tiene que tener un sello estético reconocible; cuando alguien vea ese formato tiene que reconocer que es nuestro». Consolida lo que él ya dictó para el Centro de Control (2026-11-26), el Panel de la Casa (2026-11-27) y los documentos deslizables (2026-11-29).

## La prueba del sello

Antes de entregar cualquier pieza: **¿se reconoce como nuestra sin mirar el logo?** Si la respuesta no es inmediata, la pieza no cumple esta skill. El sello lo forman, juntos: el verde petróleo esmerilado, los paneles flotantes, la tipografía Oswald/Inter, la paleta cerrada y las fotos cortadas en ángulo como en la web de la revista.

## Fondos

- **Fondo claro: blanco hielo `#EFF5F9`.** Es el fondo por defecto de documentos planos y paneles (Centro de Control, paneles, PDF de texto).
- Fondo oscuro: grafito `#12151A`, solo donde la spec del formato lo pida (portadas web, banner).
- **Documentos deslizables: rige la estética fija de la plantilla v8 (sección siguiente)** — foto integrada a fondo completo con velos petróleo. La orden anterior de «fondo claro» para este formato quedó REEMPLAZADA por la de Sergio del 2026-11-29 en la noche, al aprobar la v7/v8 contra sus ejemplos de referencia.

## Paneles y módulos — flotantes

- Los módulos que sobresalen van en **blanco `#FFFFFF`, flotantes, con elevación CLARAMENTE visible** («Efecto flotante. Que se note», Sergio 2026-11-26): sombra marcada, nunca tarjeta plana pegada al fondo.
- **Toda superficie verde petróleo lleva vidrio esmerilado real, sin excepciones:** translucidez + desenfoque de lo que hay detrás (no un color plano disfrazado). Aplica a píldoras, bandas, paneles inferiores y módulos.
- La estética hereda el lenguaje de la **web de la revista**: paneles flotantes y **fotos cortadas en ángulo** (corte diagonal), como en thebuyerspulse.com.

## Textos — siempre sólidos

- **Los textos van SIEMPRE en color sólido, opacidad plena, nunca translúcidos ni en degradado** (Sergio, 2026-11-26 y 2026-11-29). El esmerilado aplica solo a las superficies, jamás a las letras.
- Sobre verde petróleo: **letras blancas sólidas, siempre**.
- Los títulos de marca (The Buyer's Pulse, Auto Buyer's Pulse) van en verde petróleo sólido cuando van sobre claro.

## Tipografía — la de las revistas

- **Oswald** para titulares · **Inter** para cuerpo. Máximo dos familias por pieza; ninguna otra sin orden de Sergio.

## Paleta cerrada

- Verde petróleo `#004146` · `#018076` · `#00A19B` · acento `#03BFB5` · grises `#788084` / `#949398` · blanco hielo `#EFF5F9` · blanco `#FFFFFF` · grafito `#12151A`.
- El rojo no es de la casa. Ningún color fuera de esta paleta entra en una pieza (lo verifica `deliverable_spec_gate` sobre el render).

## La pastilla — la oficial de las fotos

- La marca en documentos y láminas es **la pastilla que usamos en las fotografías**: el sello rectangular oficial de `firma_sello.py` (aprobado por Sergio el 2026-11-12) — vidrio ahumado translúcido, inclinación leve a la derecha, esquinas cortadas solo en superior izquierda e inferior derecha, logo pulso + «THE BUYER'S PULSE» + «thebuyerspulse.com».
- Va **pequeña y a un lado — en este formato, a la izquierda** — y **nunca es la protagonista**: la protagonista es la noticia (titular y foto). Sin wordmarks gigantes ni logos al centro.
- En la web las fotos van limpias, sin sello; el sello es de LinkedIn y de los documentos.

## Estética fija del documento deslizable — la plantilla v8 (Sergio, 2026-11-29)

**Orden de Sergio: «modifica el skill para que siempre tenga esta estética».** Todo documento deslizable de la casa se produce con ESTA composición, lámina por lámina; no se improvisa otra. **La PRODUCCIÓN de este formato — flujo, reglas duras, auditoría y entrega — la gobierna la skill `documento_deslizable`; esta skill sigue siendo la autoridad estética que aquella aplica.** Referencia construida y aprobada en dirección por Sergio: `~/workspace/your_files/muestra-lamina-documento-claude-v8.png` (script `build-muestra-lamina-claude-v8.py`), auditada contra el perfil de referencia (v7: PASA 8/8 con anti-PPT; v8 = v7 con las correcciones de Sergio).

- **Base:** la foto real de la noticia a **fondo completo** de la lámina (1080×1350), integrada — la persona, cuando la historia la tiene, es la protagonista y va completa, con el rostro íntegro dentro del marco. Grado de color leve hacia el petróleo (la foto se tiñe de la casa sin dejar de ser la foto).
- **Velos petróleo en degradado** sobre la foto: lateral para el campo del titular (se desvanece antes de llegar a la persona), inferior para asentar la base y superior suave para la pastilla. El petróleo entra como atmósfera, no como bloque.
- **Capa gráfica translúcida:** red de nodos con líneas finas y puntos en acento, círculos que cruzan los bordes, una diagonal — confinada a las zonas oscuras, nunca sobre la persona ni sobre zonas luminosas. Es la capa que hace que el fondo trabaje.
- **Portada = SOLO el titular:** Oswald en blanco sólido con **mezcla de pesos** (la palabra-anzuelo en Oswald 700 y en el acento `#03BFB5` sólido), kicker de categoría en acento con su filete, sombra suave de profundidad bajo las letras (sin caja). El titular se compone grande y repartido: cuadra la lámina, sin hueco vacío abajo. Sin panel, sin línea de apoyo, sin marcos.
- **Láminas interiores:** el mismo fondo/foto o su continuación (fondo continuo entre láminas cuando la pieza lo permite); el texto va sobre vidrio esmerilado petróleo **sin borde blanco ni contorno marcado** o directo sobre el velo; láminas de dato con la **cifra gigante** como elemento gráfico (estilo «1,500» de TD SYNNEX) + una línea de contexto + fuente pequeña; penúltima = resumen guardable; última = un solo CTA.
- **Cierre de cada lámina:** «DESLIZA» + chevrones en acento + número de lámina + línea fina de progreso con el segmento en acento — integrado sobre el velo inferior, nunca una barra o botón tipo PPT.
- **Pastilla oficial** pequeña arriba a la izquierda, sobre el velo superior. La noticia manda; la marca acompaña.

## Enmienda 2026-11-29 (noche) — correcciones de Sergio sobre el documento de Haas

Dictadas por Sergio al rechazar la v1 del deslizable de Haas; rigen para todo documento deslizable y toda pieza con foto:

- **Velos de portada: siempre difuminados, jamás una franja dura.** Los velos sobre la foto son degradados largos y suaves, sin borde ni línea visible. **Nunca tapan al protagonista:** la persona va entera, con el rostro íntegro, en la **zona más clara** de la lámina; el titular se acomoda en la zona opuesta, sin competir con ella. Una franja vertical dura que parta a la persona en dos es un defecto bloqueante.
- **La paleta de vidrios esmerilados se usa COMBINADA:** petróleo, **gris** y **blanco** esmerilado conviven dentro de la misma pieza y, donde la composición lo permita, dentro de la misma lámina (p. ej. panel blanco esmerilado con acentos petróleo, vidrio gris junto al velo petróleo). También se combinan los efectos en capas en una misma lámina: velos difuminados + red de nodos + círculos translúcidos + fondo difuminado/bokeh, como en los ejemplos TD SYNNEX/Alumni Ventures. Nada de un solo material en bloque monocromo por documento. Texto siempre sólido: **blanco sólido sobre petróleo/gris oscuro; petróleo/grafito sólido sobre vidrio blanco o gris claro** — y nítido: cuerpo en peso fuerte (Inter-700), dibujado sobre la imagen ya aplanada, nunca texto fino sobre vidrio translúcido (eso era lo que leía «transparente»).
- **Las láminas de contenido nunca describen su foto ni imprimen la ficha de producción:** nada de «las manos de un técnico ajustan…», nada de crédito, licencia ni «foto de archivo» dentro de una lámina de contenido. El pie de una foto es narrativa editorial sobre la historia, no la descripción de la imagen. Los créditos de foto viven en el kit interno y, en lo público, solo en la lámina final de créditos, como lista discreta de fuentes.

## Regla general de producción — los skills de documentos, en todo documento

**(Orden de Sergio, 2026-11-29: «ese documento tiene que seguir todos los estándares de la producción que usamos siempre… no solamente para la redacción de LinkedIn o de la revista: en general, para emitir cualquier documento». Precisión del mismo día: «no es todos los skills, sino todos los skills que se usan para documentos — para fotos, para textos».)**

- Todo documento o pieza — de cualquier frente — se produce y se audita con **todos los skills que se usan para documentos y para cada una de sus partes**: foto → los 12 criterios FOTO de `articulo_excelente` + Prompt Maestro de Foto (profesional, bien encuadrada, que narre lo que dice el titular; ninguna cara cortada por el borde) · titular → los 13 criterios TITULAR de `articulo_excelente`, con lectura en frío · texto → los 17 criterios TEXTO de `articulo_excelente` · presentación → `data_presentation` · estética → esta skill · auditoría → `arbitro_universal` con la rúbrica de las skills leída de disco · entrega → `deliverable_spec_gate` y `entrega_unica_sin_duplicados`.
- Los básicos que Sergio nombró (foto, titular, texto) son el piso, no el techo: dentro de los skills de documentos se aplican todos los que el documento necesite para salir bien.
- Una foto que entra en cualquier documento pasa el filtro de foto completo; un titular, el de titular; un texto, el de texto. Sin excepción por tipo de documento.

## Perfil visual de referencia — los ejemplos de Sergio (2026-11-29, chat de LinkedIn)

Sergio recorrió LinkedIn y envió 9 piezas reales (TD SYNNEX ×6, Alumni Ventures ×2, EKOS/TD SYNNEX ×1) con esta orden: **«De todas estas tiene que haber un skill, para que salgan así. Bien detallado.»** Su vara declarada: las de TD SYNNEX le llaman la atención **por la gráfica, antes de ver la marca** — «cuando veo esa clase de trabajo me llama mucho a leer». Este perfil es la vara de acabado de toda pieza visual de la casa; la auditoría interna NO sustituye esta vara (precedente: la muestra v6 del deslizable pasó la auditoría de skills y Sergio la rechazó — «Está malísimo» — por verse como PPT básico frente a estos ejemplos).

### Los ejemplos, descritos

1. **TD SYNNEX — Direction of Technology Report (portada):** fondo oscuro petróleo con círculos translúcidos superpuestos (capas de vidrio); la persona NO va en un rectángulo: va **recortada** (silueta de un ejecutivo con el teléfono) integrada al fondo, ocupando la mitad izquierda; titular en blanco con mezcla de pesos; el «5» del reporte como elemento gráfico gigante dentro de un círculo; marca pequeña abajo. La foto y el fondo son UNA sola composición.
2. **TD SYNNEX — Direction of Technology (dato):** fondo petróleo oscuro con textura de red/partículas brillantes; jerarquía tipográfica extrema: «Feedback» mediano, **«1,500» enorme**, «channel partners» en negrita, «across **45** countries» con el número en grande — la cifra ES el diseño; texto blanco sólido, centrado, sin foto: la lámina de dato vive de la tipografía y la textura de fondo.
3. **TD SYNNEX × IBM — Vault/Verify (azul):** fondo azul profundo en degradado con brillo; objetos **3D de vidrio** (cubo translúcido, escudo, casco robot) sobre una plataforma flotante con luz; titular con la pregunta en grande y el apoyo debajo; logos de co-marca arriba en blanco, pequeños. Profundidad por luz, sombra y volumen 3D, no por marcos.
4. **TD SYNNEX × Cisco — «El mercado cambió»:** fondo azul marino con barras verticales translúcidas tipo gráfico de barras y un globo terráqueo de red con nodos luminosos abajo; titular con **una línea en color de acento (naranja)** y la pregunta en blanco; iconos dentro de círculos oscuros conectados por líneas punteadas. El fondo es un gráfico, no un color.
5. **TD SYNNEX — EKOS 1000 Leaders Summit:** fondo verde en degradado con formas curvas translúcidas; foto de grupo **a todo el ancho inferior, integrada** (la gente es la protagonista); en la lámina siguiente, las fotos van **inclinadas y superpuestas** como revistas/fotos impresas sobre el fondo — collage con intención, nunca rejilla de rectángulos.
6. **TD SYNNEX — NOW LIVE (Direction of Technology):** foto urbana nocturna de fondo completo; encima, un **círculo gigante de vidrio oscuro** que contiene el título y el «5»; la foto se ve a través y alrededor del círculo. La forma geométrica organiza la composición.
7. **TD SYNNEX — Cloud Competence Center (2 láminas):** **una sola foto de fondo continua que cruza las dos páginas del carrusel**; panel de vidrio de color (magenta) con el texto encima, flotando sobre la foto; lista de pilares con píldoras blancas e iconos. El carrusel se diseña como una pieza continua, no como láminas sueltas.
8. **TD SYNNEX End Point — Día del Ingeniero:** fondo verde oscuro con formas orgánicas translúcidas; la persona **recortada dentro de un arco** en la parte inferior, sonriendo a cámara con su laptop; titular blanco con una palabra subrayada con trazo de acento. La persona es la protagonista y el recorte tiene forma.
9. **Alumni Ventures (2 láminas):** fondo fotográfico **difuminado con bokeh** (verde, profundidad de campo); iconos de línea dentro de círculos translúcidos conectados por líneas finas; tipografía que **mezcla pesos dentro de la misma frase** (delgada y negrita palabra por palabra); en la segunda, capas de gráficos y gráficos de barras **semitransparentes** sobre la foto, con manos escribiendo visibles — se nota que el texto está POR ENCIMA de varias capas. Paleta profesional: verdes, azules y grises, llamativa sin ser chillona.

### Reglas destiladas — obligatorias desde estos ejemplos

- **PROHIBIDO el esquema «foto rectángulo arriba + texto abajo»** (Sergio: «no es que la foto es un rectángulo y abajo es el texto… lo otro se ve como un junior»). Es el anti-patrón n.º 1: aspecto de PPT/plantilla básica.
- **La foto se integra, no se pega:** recorte de silueta, máscara con forma (círculo, arco, ángulo), foto de fondo completo con capas encima, o collage inclinado — siempre con intención compositiva. La persona, cuando la historia la tiene, es **protagonista** (precedente Sergio: «Ves que es importante la persona»).
- **Profundidad por capas, mínimo tres:** fondo con textura/gráfico/bokeh → capa media (formas translúcidas, vidrio, gráficos semitransparentes) → texto sólido encima. Una pieza plana de un solo nivel no pasa.
- **El fondo trabaja:** gráfico de barras, red de nodos, textura de partículas, foto difuminada — nunca un color plano vacío detrás de una tarjeta.
- **Tipografía con mezcla de pesos:** dentro del titular se combinan peso ligero y negrita palabra por palabra; las cifras grandes pueden SER el elemento gráfico principal de la lámina.
- **Color con manejo profesional:** gama controlada de verdes, azules y grises (en la casa: la paleta petróleo cerrada), con UN acento como máximo por lámina; llamativo sin ser chillón.
- **Dinamismo:** ángulos, diagonales, formas que cruzan los bordes, elementos que continúan entre láminas del mismo carrusel (foto continua o fondo continuo). Nada de composición estática centrada por defecto.
- **La marca, pequeña y en su sitio** (arriba o abajo, discreta); lo que detiene el scroll es la gráfica, y al mirarla se reconoce la casa — esa es la prueba del sello llevada a su nivel real.
- **Ruta de producción:** este acabado NO se alcanza con cajas y rectángulos programados a mano alzada; se produce con las herramientas de diseño/generación de la casa (generación de imagen, Canva u otra herramienta de diseño conectada) sobre la foto real de la noticia, y se audita contra ESTE perfil, ejemplo por ejemplo. Si la herramienta no da el nivel, se cambia de herramienta — no se baja la vara (orden de Sergio: «busca una de las herramientas que tienes para hacer algo bueno»).
- **La portada lleva SOLO el titular** (Sergio, 2026-11-29, sobre la v7 aprobada en dirección: «en la primera página va solo el titular»): nada de panel ni línea de apoyo en la lámina 1 — el apoyo abre la lámina 2. El titular se compone grande y repartido para cuadrar la lámina, sin huecos vacíos abajo («cuadra bien las letras, que no quede un espacio tan vacío ahí abajo»).
- **Ningún panel con borde blanco o marco delineado sobre la foto** (Sergio, sobre la v7: «ese cuadrito con borde blanco no me termina de cuadrar»): el vidrio esmerilado se integra sin contorno blanco marcado; los bordes de luz, si van, son sutiles y nunca leen como un marco.

## Compuerta de salida (sobre el render, antes de entregar)

1. Fondo correcto para el formato (documentos planos = blanco hielo; deslizable = la estética fija v8: foto integrada con velos petróleo).
2. Paneles flotantes con elevación visible; toda superficie petróleo con esmerilado real.
3. Ningún texto translúcido ni en degradado; blanco sólido sobre petróleo.
4. Solo Oswald + Inter; solo colores de la paleta.
5. Pastilla oficial, pequeña, a un lado; la noticia manda.
6. Foto con su corte en ángulo donde el formato lo hereda de la web, y con el encuadre de su skill (sujeto completo).
7. La prueba del sello: reconocible como nuestro sin mirar el logo.
8. **Prueba anti-PPT (contra el perfil de referencia):** nada de «foto rectángulo + texto abajo»; la foto va integrada (recorte, máscara, fondo o collage); hay ≥3 capas de profundidad; el fondo trabaja (textura, gráfico o bokeh); la tipografía mezcla pesos; si la pieza se ve «como un junior» al lado de los ejemplos de TD SYNNEX/Alumni Ventures, NO PASA aunque cumpla los puntos 1–7.
