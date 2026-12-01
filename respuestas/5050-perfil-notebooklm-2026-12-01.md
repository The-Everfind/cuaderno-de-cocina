# NotebookLM — notebook.google.com/notebook/[id-de-sesion-omitido] (cuaderno nuevo «Consulta al Board sobre el Fallo del Perfil 50/50», expediente como fuente de texto copiado) — confianza 98/100

FRASE-VERIFICACION: «Sin texto de perfil no hay kit: la corrida que omite la pata queda abierta y escala en la misma corrida.»

## Dictamen por opción

(a) Compuerta en verificar_kit.py — ADOPTAR CON AJUSTES: convierte la aprobación en un hecho verificable por máquina. Ajuste exacto: la desviación expresa solo vale con (1) causa concreta y comprobable, distinta de la disponibilidad de la sesión web personal (el expediente demuestra que esa sesión sí funcionaba), (2) responsable que la firma, (3) fecha de caducidad y pieza de reemplazo o fecha de producción de la pata; si falta cualquiera, KIT_BLOQUEADO, nunca APROBADO. Además verificar que el texto de perfil no sea copia del de página y tenga longitud mínima (≥ 120 caracteres o el umbral que fije la skill).

(b) Paso numerado no omitible — ADOPTAR CON AJUSTES: necesario como punto de control, insuficiente solo (las reglas en texto ya se omitieron dos veces). Ajuste exacto: el paso debe decir «verifica la pata de perfil con el script y obedece su salida», invocar verificar_kit.py y prohibir escribir «completa», «cerrada» o «APROBADO» si la salida es distinta de cero.

(c) Guardián con cruce página-vs-perfil — ADOPTAR CON AJUSTES: como está formulado es solo detección. Ajuste exacto: debe devolver exit 1 y bloquear el cierre de la corrida y del slot; la alerta como titular es la parte visible, el bloqueo es el mecanismo. Debe correr al final de cada corrida y antes de cada cierre de slot, no solo una vez al día.

(d) Registro a nivel Centinela — ADOPTAR: prerrequisito de todo lo demás; única fuente de verdad, con producida, programada, permalink y timestamp por pata. Sin entrada, la pata se asume ausente (fail-closed).

## Mecanismo combinado

1. Registro Centinela (d) — fuente de verdad: por pieza y día, página y perfil con producida / programada / permalink / timestamp.
2. Compuerta verificar_kit.py (a) — consulta el registro y verifica el archivo de perfil (existe, longitud mínima, distinto del texto de página). Sin pata: KIT_BLOQUEADO y salida distinta de cero. Desviación solo con causa comprobable, responsable y caducidad.
3. Paso numerado (b) — invoca la compuerta y obedece su salida; si falla, corrida ABIERTA y escala en la misma corrida. No se completa por afirmación, solo por la salida del script.
4. Guardián de cruce (c) — al final de cada corrida y antes de cada cierre de slot; ante la primera pieza sin par: alerta como titular y exit 1 que impide el cierre.

Por qué la omisión se vuelve imposible: APROBADO y «corrida cerrada» dejan de ser palabras del dictamen y pasan a ser el resultado de una función determinista sobre el registro Centinela. No existe camino en el código que llegue a APROBADO o a «cerrada» sin que el registro tenga la pata de perfil con programada=true y permalink no vacío. El guardián (c) cubre el registro corrupto o desactualizado; el paso (b) fija el punto procedimental.

## Cableado exacto y listo para aplicar

Texto de skill — paso numerado en el cuerpo de las cazas (paso final, antes de cualquier cierre):

```
PASO N — CIERRE DE CORRIDA (NO OMITIBLE):
1. Ejecuta `python verificar_kit.py --pieza <ID> --dia <YYYY-MM-DD>` y lee su código de salida.
2. Si la salida es 0 y el estado es KIT_APROBADO: la corrida puede cerrarse.
3. Si la salida es distinta de 0: la corrida queda ABIERTA. Escribe como titular: "CORRIDA ABIERTA — pieza <ID> sin pata de perfil — <YYYY-MM-DD>".
4. Escala en la misma corrida (no en la siguiente, no al final del día).
5. PROHIBIDO escribir "KIT APROBADO", "completa" o "cerrada" mientras la salida sea distinta de 0.
6. Una desviación expresa solo es válida si consta como DESVIACION_APROBADA_PERFIL con causa comprobable, responsable y fecha de caducidad.
```

Check de script — verificar_kit.py:

```python
def verificar_pata_perfil(kit_path):
    """Compuerta: sin texto de perfil no hay kit."""
    perfil_file = kit_path / "texto_perfil.md"
    pagina_file = kit_path / "texto_pagina.md"
    if not perfil_file.exists():
        return False, "FALTA texto_perfil.md"
    contenido = perfil_file.read_text(encoding="utf-8").strip()
    if len(contenido) < 120:
        return False, "texto_perfil.md vacío o demasiado corto"
    if pagina_file.exists():
        pagina = pagina_file.read_text(encoding="utf-8").strip()
        if hash(contenido) == hash(pagina):
            return False, "texto_perfil.md idéntico al texto de página"
    return True, "OK"
# Si verificar_pata_perfil() es False y no hay DESVIACION_APROBADA_PERFIL con
# causa comprobable, responsable y caducidad, el estado es KIT_BLOQUEADO y el
# script sale con código 1. Ningún camino puede escribir KIT_APROBADO.
```

Cláusula de cron — guardián de cruce:

```bash
python guardian_cruce.py --dia $(date +%F) || {
  echo "GUARDIAN: pieza sin par — corrida ABIERTA, escalando en la misma corrida"
  exit 1
}
# guardian_cruce.py lee el registro Centinela, cruza página-vs-perfil por pieza
# y día, y sale con código 1 ante la primera pieza sin su par, publicando la
# alerta como titular con pieza, día y pata faltante.
```

Esquema mínimo del registro Centinela:

```
centinela.patas: { pieza_id, dia, pata: 'pagina'|'perfil',
                   estado: 'producida'|'programada', permalink, ts }
# Índice único (pieza_id, dia, pata). Sin entrada, la pata se asume
# ausente (fail-closed).
```

Confianza: 98/100. La combinación registro → compuerta → paso numerado → guardián elimina el camino de código que hoy permite cerrar sin perfil. No es 100 porque la garantía depende de que el registro Centinela se escriba de forma atómica en cada pata y de que ningún script legacy escriba «APROBADO» por fuera del flujo; auditar en la primera semana de aplicación.
