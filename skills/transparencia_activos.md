---
name: transparencia_activos
description: Transparencia real y tamaños múltiples para logos e iconos, por la ruta más rápida verificada: los generadores (Gemini) NO entregan alfa real — no se les pide dos veces; la transparencia se hace acá con el script rembg de Gemini/Sergio o con la conversión del tablero dibujado, y se verifica sobre fondo oscuro antes de entregar.
---

# Transparencia de activos — la ruta rápida (orden de Sergio, 2026-12-03)

**Skill única de transparencia de la casa** (fusión B3, 2026-12-04): la antigua skill `transparencia_rembg_rapida` quedó derogada y su contenido exclusivo vive trasplantado acá; no existe otra skill de transparencia invocable.

## Hecho verificado que manda (Gemini, de su propia boca, 2026-12-03 20:00 PT)
Los generadores de imágenes (Gemini web incluido) entregan archivos OPACOS: si se les pide fondo transparente DIBUJAN el tablero de ajedrez. No pueden entregar PNG con canal alfa, ni archivos sueltos por código, ni varios tamaños, ni un ZIP. **No gastar ciclos pidiéndolo otra vez**: el generador dibuja; la transparencia y los tamaños se producen acá.

## Ruta 1 — Script rembg (fondos fotográficos o blancos; el script que Gemini le dio a Sergio)
Archivo listo para ejecutar: `procesar_assets_pymeio.py` en esta misma carpeta de skill (copia fiel del código de Sergio/Gemini).
- Entrada: carpeta `assets_raw/` junto al script, con el logo (su nombre contiene «logo») y los iconos originales (.webp/.jpg/.png).
- Salida: `pyme-io-assets/logo/` (1727×624 · 864×312 · 512×185) y `pyme-io-assets/iconos/{1600px,512px,256px,128px}/`, todo PNG con alfa, remuestreo LANCZOS.
- Parámetros firmados: `remove(img, alpha_matting=True, alpha_matting_foreground_threshold=240, alpha_matting_background_threshold=15, alpha_matting_erode_size=8)`.
- Instalación única: `pip install rembg pillow onnxruntime` (la primera corrida descarga el modelo u2net; ese costo se paga UNA vez — dejar el entorno y el modelo cacheados para que las siguientes corridas sean directas).
- Riesgo VERIFICADO (corrida completa 2026-12-03): con vidrio esmerilado claro, u2net interpreta la losa como fondo y la ELIMINA — pasó en 25 de 26 iconos del set oficial y el logo quedó con niebla blanca en las letras. **Conclusión firmada: para NUESTRO set de vidrio, rembg NO es la ruta; manda la Ruta 2.** rembg queda solo para objetos opacos y saturados sin vidrio claro. La corrida queda en disco como registro (`pyme-io-assets/` del proyecto web), sin cablear.

### Entorno permanente de rembg (trasplantado de la skill derogada — fusión B3/K-10, 2026-12-04)
- Instancia viva para Pyme IO: `~/workspace/web-pyme-io-final/herramientas/` (script + venv) con entrada en `~/workspace/web-pyme-io-final/assets_raw/` y salida en `~/workspace/web-pyme-io-final/pyme-io-assets/`. El modelo u2net queda en caché en `~/.u2net/u2net.onnx` (176 MB, descargado el 2026-12-03).
- Instalación con GPU en el PC de Sergio (RTX 5080): `pip install rembg[gpu] pillow onnxruntime`.
- **NO BORRAR (orden de Sergio, 2026-12-03 20:05 PT): el entorno rembg instalado y el modelo quedan guardados permanentemente en el servidor de Jarvis; ninguna limpieza los toca.**

## Ruta 2 — Conversión del tablero dibujado (láminas de Gemini con «transparencia» simulada)
Determinista, sin IA, segundos por lámina. Probada el 2026-12-03 en el logo (1728×624) y en la lámina de 27 iconos (27/27 limpios):
1. Medir los dos tonos del tablero en el borde de la imagen.
2. Máscara estricta: píxeles que coinciden con alguno de los dos tonos (distancia euclídea ≤26, dispersión de canales ≤12, valor ≥200) **y grises estrictamente neutros** (|B−R| ≤ 5) — la losa de vidrio es azulada y así queda protegida.
3. Conservar solo la parte de la máscara CONECTADA AL BORDE (flood fill): los brillos interiores del vidrio no conectan y quedan intactos. Vaciar también los bolsillos encerrados que contengan ambos tonos (contramarcas de letras como P, e, O).
4. Crecer la máscara sobre los grises neutros vecinos (dispersión ≤16, valor ≥130) para absorber la sombra que el objeto proyectaba sobre el tablero y el antialias entre casillas.
5. Suavizado de frontera de 1–2 px según distancia al tono (alfa parcial), para que el borde no salga dentado.
6. Si la fuente es una LÁMINA: primero cortar por retícula detectada por contenido (filas/columnas y límites de cada losa, con compuesto de control visual de las cajas), excluyendo las bandas de rótulos de texto de cada recorte.

## Verificación obligatoria antes de entregar (sin esto no hay entrega)
- Canal alfa real en cada PNG y las 4 esquinas en alfa 0.
- Píxeles de color fuerte del original preservados en alfa 255 ≥ 99,9 %.
- Lámina de contacto de TODO el set sobre fondo grafito #12151A, revisada a ojo: sin restos de tablero, sin losas recortadas ni bordes comidos.
- Conteo exacto de archivos por tamaño contra la lista pedida.

## Uso
Los activos resultantes sirven para la web Y para presentaciones/PPT (por eso la escalera de tamaños completa se genera siempre, no solo el tamaño del momento).

## Ruta 3 — Nodaro (quitafondos de Recraft, web) — verificada en vivo 2026-12-03
- Prueba y pasada completa EJECUTADAS y verificadas sobre el set de vidrio de Pyme IO: el vidrio SOBREVIVE ENTERO (color y volumen; rembg lo amputaba) y las letras salen SIN niebla. Salida a resolución completa, sin reducción.
- Tres comportamientos firmados: (1) el vidrio queda ESMERILADO — no se ve a través de él (la propia FAQ de Nodaro lo advierte); (2) se COME todo texto suelto de la imagen (los rótulos bajo las losas desaparecen: si el texto importa, va fuera de la imagen); (3) el plan gratis estampa marca de agua «Nodaro.ai» en la esquina inferior derecha del lienzo — si cae en margen vacío, se retira por componentes al cortar (verificado: componentes pequeños separados, abajo a la derecha).
- Cuenta: registro solo con Google; plan gratis con 300 créditos; cada quitafondo cuesta 4 créditos. Pasada del 2026-12-03: logo + lámina entera + 2 losas sueltas = 16 créditos, $0.
- Truco de la lámina: subir la lámina ENTERA en una pasada (4 créditos) y cortar local por componentes sale igual que losa por losa y cuesta 27× menos; EXCEPCIÓN verificada: dos losas que se TOCAN en la lámina quedan con muesca en el borde común al separarlas — esas se reprocesan sueltas desde el original.
- Productos de esa corrida: `~/workspace/iconos-pyme-io/nodaro-2026-12-03/` (27 losas + logo limpio + lámina de contacto v2).
