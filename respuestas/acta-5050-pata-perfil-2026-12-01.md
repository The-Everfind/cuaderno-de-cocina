# Acta de cierre — Ronda del board: la pata de perfil del 50/50 se cae por omisión de la corrida (2026-12-01)

Orden de Sergio (2026-12-01 09:35 PT): «Manda ese problema al board, para que lo solucione.» Esta ronda dictamina y trae el cableado listo; NO aplica el mecanismo — la aplicación la hace el frente de LinkedIn con esta acta. Sergio fuera del flujo.

FRASE-VERIFICACION: «Sin texto de perfil no hay kit: la corrida que omite la pata queda abierta y escala en la misma corrida.»

## Desviación declarada (repo)

- SHA del HEAD obtenido por la API pública de GitHub: 2f7a1fa14d540d01884227fc57a5e84d47088a4b. URL cruda fijada construida: https://raw.githubusercontent.com/The-Everfind/cuaderno-de-cocina/2f7a1fa14d540d01884227fc57a5e84d47088a4b/expedientes/consulta-5050-pata-perfil-2026-12-01.md
- Esa URL y la de main devuelven 404 (verificado dos veces, con un ciclo de espera entre ambas): el expediente aún no aparece en el repo porque la sincronización va con retraso. Primera llamada a la API de GitHub además devolvió límite de tasa.
- Aplicada la ruta prevista en el cuerpo de la ronda: asientos de API (Cohere, GLM) despachados con el texto local completo; asientos de navegador despachados con el texto completo pegado (Perplexity también, como manda su excepción). Ningún asiento recibió solo la URL.

## Votos (10 con voto · 4 sin voto)

Confianzas: Gemini 94 · ChatGPT 96 · Claude 78 · DeepSeek 92 · Qwen 95 · NotebookLM 98 · Perplexity 78 · Mistral 88 · Cohere 95 · GLM 95.
Nota de fidelidad: Mistral no citó la FRASE-VERIFICACION literal al inicio (abre en su sección 2); los demás votantes sí. Las respuestas de los asientos web se guardaron tal como las devolvió el despacho de navegador; varias llegaron con redacción casi idéntica entre sí (convergencia registrada tal cual, sin corregir).

### Dictamen convergente por opción

**(a) Compuerta en verificar_kit.py — ADOPTAR CON AJUSTES (8 con ajustes · 2 adoptar: Cohere, GLM · 0 rechazar).**
Ajuste convergente: la compuerta verifica existencia del archivo de texto de perfil, longitud mínima ≥ 120 caracteres y hash distinto del texto de página. La desviación expresa solo vale como DESVIACION_APROBADA_PERFIL con causa concreta y comprobable — nunca una causa de capacidad («no hubo sesión web»: el expediente prueba que la sesión funcionaba) —, responsable que la firma y fecha de caducidad (DeepSeek/Qwen: o decisión de producto firmada con pieza de reemplazo programada). Sin los tres campos: KIT_BLOQUEADO, nunca APROBADO; fail-closed ante cualquier duda.

**(b) Paso numerado no omitible en las cazas — ADOPTAR CON AJUSTES (9 con ajustes · 1 adoptar: GLM · 0 rechazar).**
Ajuste convergente: el paso es de VERIFICACIÓN, no de producción: invoca verificar_kit.py y obedece su salida. Solo es texto si no invoca el script — y el texto solo ya falló dos veces en tres días. Si la salida no es APROBADO/AMBAS_PATAS_OK, la corrida queda ABIERTA y escala en la misma corrida; prohibido escribir «completa», «cerrada» o «APROBADO».

**(c) Guardián con cruce página-vs-perfil — ADOPTAR CON AJUSTES (8 con ajustes · 1 adoptar: Cohere · 1 rechazar: GLM, por ser validación pasiva si va solo).**
Ajuste convergente que responde al rechazo de GLM: el guardián NO es solo alerta — devuelve exit 1 y BLOQUEA el cierre de la corrida y del slot; la alerta como titular es la parte visible. Corre al final de cada corrida y antes de cada cierre de slot (no una sola vez al día), con pieza, día y pata faltante exactos.

**(d) Registro a nivel Centinela de las patas por pieza — ADOPTAR (6 adoptar · 2 adoptar con ajustes: Gemini, Mistral · 2 rechazar: Cohere y GLM, por ser «solo registro histórico» si va solo).**
La mayoría lo adopta como prerrequisito y única fuente de verdad: sin registro no hay compuerta que consultar ni cruce posible. Los dos rechazos apuntan a (d) en solitario; en el mecanismo combinado el registro no previene solo — previene porque (a) y (c) leen de él y derivan el estado. Ajustes (Gemini/Mistral): campos por pata producida, programada, permalink y timestamp; escritura atómica por pata; sin entrada, pata ausente (fail-closed).

## Mecanismo combinado ganador

Orden de capas: **(d) Registro Centinela → (a) Compuerta en verificar_kit.py → (b) Paso-gate de cierre en las cazas → (c) Guardián bloqueante de cruce.**

Por qué la omisión se vuelve imposible y no solo detectable: los estados «KIT APROBADO» y «corrida cerrada» dejan de ser afirmaciones que la corrida escribe en su dictamen y pasan a ser el resultado de una función determinista sobre el registro Centinela. Si la pata de perfil no existe en el registro (o su archivo falta, es corto o es copia del de página), ningún camino del código produce APROBADO ni CERRADA: la omisión se vuelve no representable en el estado del sistema. El guardián (c) es la red de seguridad ante un registro corrupto o desactualizado, y el paso (b) fija el punto procedimental donde la verificación ocurre. Advertencia compartida por la mayoría: auditar en la primera semana que ningún script legacy escriba «APROBADO» por fuera de este flujo y que el registro se escriba de forma atómica.

## EL CABLEADO EXACTO Y LISTO PARA APLICAR

### 1. Texto de skill — paso en el cuerpo de las cazas (paso final, antes de cualquier cierre)

```
PASO N — CIERRE DE CORRIDA (NO OMITIBLE):
1. Ejecuta `python verificar_kit.py --pieza <ID> --dia <YYYY-MM-DD> --requiere-patas pagina,perfil` y lee su código de salida.
2. Si la salida es 0 y el estado es KIT_APROBADO: la corrida puede cerrarse.
3. Si la salida es distinta de 0: la corrida queda ABIERTA. Escribe como titular: "CORRIDA ABIERTA — pieza <ID> sin pata de perfil — <YYYY-MM-DD>".
4. Escala en la misma corrida (no en la siguiente, no al final del día).
5. PROHIBIDO escribir "KIT APROBADO", "completa" o "cerrada" mientras la salida sea distinta de 0.
6. Una desviación expresa solo es válida si consta como DESVIACION_APROBADA_PERFIL con causa comprobable (nunca de capacidad), responsable y fecha de caducidad.
```

### 2. Check de script — verificar_kit.py (antes de cualquier APROBADO)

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

def estado_kit(pieza, dia):
    patas = centinela.leer_patas(pieza, dia)  # {'pagina': ..., 'perfil': ...}
    if not patas.get('pagina'):
        return 'KIT_BLOQUEADO_SIN_PAGINA'
    if not patas.get('perfil'):
        return 'KIT_BLOQUEADO_PATA_PERFIL_PENDIENTE'  # nunca APROBADO
    if not (patas['pagina'].programada and patas['perfil'].programada):
        return 'KIT_BLOQUEADO_PROGRAMACION_INCOMPLETA'
    return 'KIT_APROBADO'
# La función que escribe el estado final de la corrida DEBE llamar estado_kit()
# y abortar el cierre si el retorno empieza por 'KIT_BLOQUEADO'.
# Si verificar_pata_perfil() es False y no hay DESVIACION_APROBADA_PERFIL con
# causa comprobable, responsable y caducidad, el estado es KIT_BLOQUEADO y el
# script sale con código 1. Ningún camino puede escribir KIT_APROBADO.
```

### 3. Cláusula de cron — guardián de cruce (al final de cada corrida y antes de cada cierre de slot)

```bash
# Guardián página-vs-perfil: bloquea el cierre si falta una pata.
python guardian_cruce.py --dia $(date +%F) || {
  echo "GUARDIAN: pieza sin par — corrida ABIERTA, escalando en la misma corrida"
  exit 1
}
# guardian_cruce.py lee el registro Centinela, cruza página-vs-perfil por pieza
# y día, y sale con código 1 ante la primera pieza sin su par, publicando la
# alerta como titular con pieza, día y pata faltante.
```

### 4. Esquema del registro Centinela

```
centinela.patas: { pieza_id, dia, pata: 'pagina'|'perfil',
                   producida: bool, programada: bool, permalink: str, ts }
# Índice único (pieza_id, dia, pata). Escritura atómica por pata.
# Sin entrada en el registro, la pata se asume ausente (fail-closed).
```

## Sin voto, con causa

- **MiniMax** — sin voto: aceptó el encargo e investigó, anunció que escribía el dictamen y no entregó veredictos ni confianza en ~15 min (aviso «Fewer than 1,000 Credits remain» visible). Un intento, sin reintento.
- **Kimi** — sin voto: kimi.com exige login sin opción Google en ese dominio (QR WeChat / teléfono +86 / SSO) y kimi.ai carga en blanco. Un intento.
- **Grok** — sin voto: grok.com devolvió página de bloqueo («Your request was blocked.»). Un intento.
- **Copilot** — sin voto: no se intentó; canal inoperante por orden vigente.

## Archivos de la ronda

Respuestas individuales en ~/workspace/board-arquitectura/cola-repo/respuestas/5050-perfil-<ia>-2026-12-01.md (gemini, chatgpt, claude, deepseek, qwen, notebooklm, perplexity, mistral, cohere, glm con voto; minimax, kimi, grok, copilot sin voto con causa). Expediente: ~/workspace/board-arquitectura/cola-repo/expedientes/consulta-5050-pata-perfil-2026-12-01.md.
