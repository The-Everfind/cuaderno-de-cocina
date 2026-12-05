# Plantilla portada revista — la tarjeta de noticia de The Buyer's Pulse

Produce la portada tipo revista de una noticia de The Buyer's Pulse (y, con su pastilla propia, de Auto Buyer's Pulse): foto fotorrealista a pantalla completa, titular arriba a la izquierda con la palabra-anzuelo en turquesa y la pastilla oficial abajo a la derecha. Se usa cuando Sergio o producción piden la portada de una noticia — p. ej. «haz la portada de esta noticia» o «portada tipo revista». NO usar para el documento deslizable (rige `documento_deslizable`), para láminas interiores ni para decidir el titular o la foto (rigen los criterios TITULAR y FOTO de `articulo_excelente`).

## La regla

El ejemplo que Sergio presenta es la plantilla: la entrega se reproduce ~99 % parecida a la pieza aprobada (orden de Sergio, 2026-12-01: «Cuando yo te presento un ejemplo… tómalo como un skill»). Pieza aprobada de referencia: `~/workspace/imagine_media/portada-tbp-anthropic-quantum-v5-2026-11-30.jpg` (Anthropic / cifrado post-cuántico, sobre el ejemplo «traded» que Sergio mostró el 2026-11-30).

## Spec de Sergio — verbatim (llamada del 2026-12-01; manda sobre cualquier duda)

- Pastilla oficial de The Buyer's Pulse **ABAJO A LA DERECHA** (no arriba).
- Acentos en **TURQUESA** de la paleta TBP.
- Tipografías **Oswald** (título) e **Inter** (cuerpo).
- **SIN** raya negra inferior, **SIN** «sources» y **SIN** flecha — esos elementos eran del ejemplo ajeno, no del estilo TBP.
- **Protagonista único = identificado en la pieza (Sergio, 2026-12-01):** si la foto tiene UNA sola persona como protagonista, la portada lleva su **nombre** (y su cargo cuando aplique) visible en la propia imagen. Si la persona no está identificada, esa foto NO sale como portada — una cara gigante sin nombre no se publica. El nombre se ubica en una zona que **no tape la cara ni la figura** de la persona y que **no se cruce con la pastilla** de abajo a la derecha.

## La plantilla (destilada de la pieza aprobada v5)

- **Lienzo:** vertical 1376×1824 px (proporción 3:4).
- **Foto:** fotorrealista, a pantalla completa (full-bleed), la escena es la portada entera — sin marcos, sin paneles, sin barras.
- **Titular:** arriba a la izquierda; márgenes ≈4 % a la izquierda y ≈4 % arriba; Oswald, blanco sólido, grande (en la referencia, 4 líneas que ocupan ~20 % del alto); la **palabra-anzuelo va en el acento turquesa `#03BFB5` sólido**, el resto en blanco — nunca todo el titular de un solo color si hay palabra-anzuelo.
- **Pastilla:** solo la oficial, estampada al final con `firma_sello.py` en su posición de foto (`--pos br`): abajo a la derecha, ≈38 % del ancho del lienzo, márgenes ≈3 % a la derecha y ≈3 % abajo. Nunca dibujada por el generador de imágenes, nunca arriba, nunca al centro.
- **Dentro de la imagen no entra nada más:** sin barra inferior de ningún color, sin texto de fuentes, sin botones ni flechas circulares, sin wordmark de texto suelto como marca. Las fuentes se citan donde manda la regla de la casa (al final del artículo en la revista; en LinkedIn no van).
- Paleta y pastilla en su forma general: rige `estetica_de_la_casa` (se cita, no se reimprime).

## Pasos de producción (verificados el 2026-11-30)

1. Generar o editar la escena fotorrealista con el titular ya compuesto (posición, tipografía y acento de la plantilla).
2. Eliminar por edición todo elemento ajeno que el generador haya metido (barra, fuentes, flecha, marca dibujada) hasta dejar la foto limpia.
3. Estampar la pastilla solo con el script oficial `firma_sello.py --pos br`.
4. Verificar el render final contra la compuerta de abajo, mirándolo — nunca de memoria ni por el nombre del archivo.
5. Cada versión sale con **nombre de archivo nuevo** (el cliente de Sergio cachea por nombre).

## Compuerta de verificación visual (sobre el render exacto que se entrega)

1. Pastilla oficial abajo a la derecha, pequeña frente a la noticia; ninguna marca arriba ni al centro.
2. Cero raya o barra inferior, cero línea «sources», cero flecha o botón circular.
3. Titular arriba a la izquierda, blanco sólido, con la palabra-anzuelo en turquesa `#03BFB5`.
4. Solo Oswald + Inter; solo colores de la paleta cerrada de `estetica_de_la_casa`.
5. Foto full-bleed sin marcos ni paneles; ningún texto translúcido ni en degradado.
6. Comparación lado a lado con la pieza aprobada v5: si no se parece ~99 % en estructura, no se entrega — se corrige o se encarga a la herramienta que dé el nivel.
7. La prueba del sello de `estetica_de_la_casa`: reconocible como nuestra sin mirar el logo.
8. Si la foto es de una sola persona: su nombre está en la pieza, no tapa su cara ni su figura, y no toca la pastilla. Persona protagonista sin identificar = portada rechazada, no se entrega.

## Límites

- No reemplaza a `estetica_de_la_casa` (autoridad estética general y de la pastilla), ni a `articulo_excelente` (el titular y la foto se juzgan con sus criterios), ni a `deliverable_spec_gate` (la entrega se verifica con su compuerta).
- La sección «Plantilla — portada de revista» de `estetica_de_la_casa` describe esta misma plantilla en su versión estética; esta skill es el procedimiento operativo de producción — ante conflicto de forma manda la spec verbatim de Sergio de arriba.
- No aplica a la apariencia de Pyme IO ni a formatos con plantilla propia vigente (deslizable v8, banner).
