#!/usr/bin/env python3
"""Distribución óptima al board — skill distribucion_optima_al_board.

Dado un payload (archivo de texto) y un asiento destino, decide el canal
óptimo y, si el canal es web, fracciona el payload en la MENOR cantidad de
bloques que el tope utilizable verificado de ese destino permite.

Canales, en orden: api > repo > web.
- api:  el destino tiene conector operativo; no hay fraccionamiento aquí,
        la llamada la hace el conector (rige su CONNECTOR.md).
- repo: el destino lee «cuaderno-de-cocina»; la "entrega" es UN comando
        con la URL, sin texto (rige propagacion_actualizaciones_skills).
- web:  bloques al tope del destino, cada uno con la apertura de
        optimización única.

Topes: fuente vigente = tabla «Topes utilizables por mensaje» de la skill
propagacion_actualizaciones_skills (grabados por orden de Sergio,
2026-12-01). Si una cifra difiere entre la skill y esta tabla, manda la
skill y esta tabla se corrige en la misma corrida.

COMPUERTA DE PAQUETES (estándar firmado del board de prompts, 2026-12-03;
aplicación ordenada por Sergio el 2026-12-04): cuando el payload es un
PAQUETE DE ENCARGO a una IA externa se distribuye con --paquete y, antes
de emitir plan o escribir bloque alguno, el payload debe pasar
validar_paquete.py contra el estándar firmado; sin paquete válido el
despacho se rechaza (exit 1, errores nombrados). El proveedor de la
compuerta sale del destino (o de --proveedor). Los payloads que no son
paquetes de encargo (p. ej. skills que se propagan) no llevan --paquete
y siguen su ruta vigente.
"""
import argparse
import math
import os
import sys

APERTURA = (
    "[Parte {n} de {total} — una sola optimización: este bloque forma parte de "
    "un único paquete; el fraccionamiento obedece al tamaño del paquete frente "
    "al límite de mensajes de los planes gratuitos.]\n\n"
)

# asiento: canal preferente, tope por bloque (bytes de texto) si es web,
# nota operativa. None = sin tope de volumen alcanzado/probado.
ASIENTOS = {
    "cohere":     {"canal": "api",  "tope": None,   "nota": "Conector custom.cohere; distribución 20/20 cerrada por API."},
    "groq":       {"canal": "api",  "tope": 23000,  "nota": "Relevo API $0 (conector custom.groq). TPM gratuito VERIFICADO: 8.000 tokens/min (413 con 30.745 tokens, 2026-12-02) — paquetes pesados se fraccionan en bloques de ≤23.000 B con síntesis final y reemisión tras el estado final verificado (paso 8 de la skill). Uso restringido: votos y consultas cortas; el fraccionado es la excepción ajustada, no la ruta por defecto."},
    "cloudflare": {"canal": "api",  "tope": 28000,  "nota": "Workers AI Llama 3.3 70B (conector custom.cloudflare-workers-ai). VERIFICADO 2026-12-02: 112.653 B en una llamada → 413 Payload Too Large; ajuste = fraccionar a 28.000 B con síntesis (paso 8 de la skill)."},
    "zai":        {"canal": "api",  "tope": 28000,  "nota": "Z.ai GLM (conector custom.zai). VERIFICADO 2026-12-02: paquete de 112.653 B agota el timeout del helper (60 s); ajuste = fraccionar a 28.000 B con síntesis (paso 8 de la skill)."},
    "gemini":     {"canal": "repo", "tope": 35419,  "nota": "Lee el repo (prueba verificada). Web: sin tope alcanzado hasta ~35 KB. API gratuita viva para consultas cortas (custom.gemini-gratis, verificado 2026-12-01)."},
    "chatgpt":    {"canal": "repo", "tope": 10000,  "nota": "Lee el repo (prueba verificada). Web: 10.000 caracteres como texto; sobre eso el pegado se vuelve adjunto y gasta subidas (3/día)."},
    "claude":     {"canal": "repo", "tope": None,   "nota": "Lee el repo (prueba verificada). Web free: pocas tandas; tope numérico por determinar en la misma corrida."},
    "deepseek":   {"canal": "repo", "tope": 35419,  "nota": "Lee el repo (prueba verificada). Web: sin tope alcanzado hasta ~35 KB; acepta textos largos como adjunto .txt."},
    "notebooklm": {"canal": "repo", "tope": None,   "nota": "Ingiere el repo como fuente. Cada fuente declara que es parte de la misma optimización."},
    "perplexity": {"canal": "web",  "tope": 35419,  "nota": "NO lee el repo (su lector no obtuvo el contenido): recibe el texto completo en bloques grandes; su límite es de persistencia, no de tamaño."},
    "mistral":    {"canal": "web",  "tope": 35419,  "nota": "Su límite es de MENSAJES (~7/sesión observados), no de tamaño: pocos bloques, los más grandes posibles."},
    "kimi":       {"canal": "web",  "tope": 4000,   "nota": "4.000 B en línea; sobre eso pasa a adjunto. Asiento en reemplazo por orden de Sergio (2026-12-01)."},
    "grok":       {"canal": "web",  "tope": 35419,  "nota": "Sin tope alcanzado; su límite gratuito no anuncia hora de liberación."},
    "minimax":    {"canal": "web",  "tope": 35419,  "nota": "Distribución 20/20 cerrada por web; tope fino por determinar en la misma corrida si se redistribuye."},
    "Muse":       {"canal": "interno", "tope": None, "nota": "Miembro interno (el agente de Jarvis dentro del board): sin transporte web ni pegado; lee el repo directo por el conector de GitHub y recibe el material en su propio contexto."},
}

REPO_SKILL_URL = "https://github.com/The-Everfind/cuaderno-de-cocina/blob/main/skills/{nombre}.md"

# ── Compuerta de paquetes (ver docstring): ruta del validador del estándar
# firmado y correspondencia destino → proveedor de la compuerta. Los
# destinos sin clave propia usan «openrouter» (tope genérico de 60.000 B);
# --proveedor permite fijarla expresamente en la corrida.
RUTA_VALIDADOR = os.path.expanduser(
    os.environ.get("VALIDAR_PAQUETE_PY",
                   "~/workspace/contexto-completo-prompts/validar_paquete.py"))
PROVEEDOR_POR_DESTINO = {
    "cohere": "cohere", "groq": "groq", "cloudflare": "cloudflare",
    "zai": "zai", "gemini": "gemini", "grok": "grok",
}


# L-16 (Board Interno 2026-12-04): la implementación vive UNA sola vez en
# ~/workspace/contexto-completo-prompts/errores_paquete.py y se importa; no
# se reimplementa en este script (antes duplicada en distribuir.py y
# enjambre.py — F-16).
sys.path.insert(0, os.path.expanduser("~/workspace/contexto-completo-prompts"))
from errores_paquete import errores_de_paquete as _errores_de_paquete_impl


def _errores_de_paquete(ruta_archivo, proveedor):
    return _errores_de_paquete_impl(ruta_archivo, proveedor, RUTA_VALIDADOR)

# Optimizaciones de velocidad (Sergio, 2026-12-01): viven en este script para
# que cada corrida las aplique sin gastar tokens razonándolas de nuevo.
# Vía rápida para consultas y votos (distinto de la distribución de skills):
VIA_RAPIDA = {
    "gemini": "API GRATUITA (conector custom.gemini-gratis, CONECTADO y verificado en vivo el 2026-12-01: 50 modelos listados y generate respondiendo) para votos y consultas cortas; el material largo va por el repo. Solo las llamadas necesarias (cuota limitada); ante un 429 se baja al comando al repo, sin reintentar. El conector de pago custom.gemini sigue FUERA del flujo. Notas operativas: gemini-2.5-flash-lite devuelve 404 con esta llave («no longer available to new users») — usar modelos vigentes de la lista; los modelos que piensan consumen tokens de salida en pensamientos: max-tokens generoso (≥300) o el texto visible vuelve vacío. OJO (verificado el 2026-12-01): la API NO lee URLs — no puede ir a buscar la skill al repo; las actualizaciones de skills de Gemini van por su app web con el comando al repo, y la API queda para votos y consultas con el material dentro de la llamada.",
    "cohere": "API (conector custom.cohere).",
    "groq": "API (conector custom.groq) — relevo del frente API de Cohere; solo funciones cortas que suman, su cuota se cuida.",
    "chatgpt": "Web (su plan gratuito no tiene API): comando de una línea al repo.",
    "claude": "Comando de una línea al repo.",
    "deepseek": "Comando de una línea al repo.",
    "perplexity": "Web: bloques grandes al tope; no lee el repo.",
    "mistral": "Web: pocos bloques grandes (su límite es de mensajes).",
    "minimax": "Web: bloques al tope.",
    "grok": "Web: bloques al tope (cuando su límite gratuito se levante).",
    "Muse": "Interno: sin transporte ni sesión web; acceso directo al repo y a los archivos de la casa.",
}

# Cuidado de cuota API (Sergio, 2026-12-01: «Gemini tiene un uso de API
# limitado»): toda ruta API consume cuota del proveedor — se usa solo para
# lo necesario, con ritmo anti-límite; ante la primera señal (429) se baja
# al siguiente canal de la escalera, sin forzar reintentos.
# Consulta por API con cuota cuidada (Sergio, 2026-12-01: Gemini se usa por
# su API gratuita «de esa forma, cuidando la cuota»): para los asientos con
# API de cuota escasa, la consulta es UNA llamada puntual y comprimida por
# el programa del conector; el material largo NUNCA va por API — va por el
# repo. El comando exacto vive aquí para no gastar tokens razonándolo.
CONSULTA_API = {
    "gemini": (
        "python3 ~/workspace/custom-connectors/custom.gemini-gratis/bin/gemini_api.py "
        "generate --model gemini-3.5-flash-lite --prompt \"<pregunta puntual, comprimida>\" "
        "--max-tokens 1024"
    ),
}

CUIDADO_CUOTA = (
    "Cuota: esta ruta consume cuota del proveedor — solo las llamadas "
    "necesarias; ante un 429, bajar al siguiente canal sin reintentar. "
    "Las IAs valiosas con cuota escasa se reservan para las funciones que "
    "realmente suman; el trabajo pesado va por el repo o por asientos de "
    "cuota amplia (principio de Sergio, 2026-12-01)."
)

# Ciclo de vida de la conversación web de cada asiento (Sergio, 2026-12-01:
# «no un montón de conversaciones nuevas — usas un chat por una determinada
# cantidad de tiempo, luego haces otro nuevo y borras el anterior»): las
# conversaciones no tienen tope de mensajes; lo que se satura es la ventana
# de contexto, y una conversación saturada pierde fiabilidad.
CICLO_CONVERSACION = (
    "Conversación: UNA sola de trabajo por asiento, por un período. "
    "Al saturarse el contexto se abre la sucesora y se BORRA la anterior; "
    "no se acumulan conversaciones."
)

# Proceso completo cuando Sergio dice «va al board» (orden de Sergio,
# 2026-12-02; fuente: skill board_cinco_principales, sección «El proceso
# completo cuando Sergio dice «va al board»»). Este plan manda en cada
# corrida: ninguna distribución es una ronda suelta, es un paso del proceso.
PRE_VUELO_DESPACHO = (
    "PRE-VUELO DE DESPACHO — OBLIGATORIO ANTES DE TODO DESPACHO DE "
    "CONSTRUCCIÓN (afinamiento 2026-12-03 de la skill "
    "protocolo_resolucion_contingencia, orden de Sergio: «para que no "
    "suceda otra vez»): ningún encargo de construcción sale sin declarar "
    "por escrito (a) el DIRECTORIO exacto de trabajo; (b) la AUTORIZACIÓN "
    "VIGENTE que lo cubre, citada con fecha y texto — si no existe o no "
    "cubre el directorio, se obtiene o se registra ANTES del despacho, "
    "nunca se descubre chocando; (c) la RUTA ALTERNA si aparece una marca "
    "de riesgo o un bloqueo de plataforma sobre ese directorio (trabajo "
    "por piezas, redespacho con la autorización citada en el propio "
    "encargo, o problema EN CONSULTA con el frente avanzando en lo demás) "
    "— el despacho no muere en silencio ni escala a Sergio una "
    "autorización ya registrada. AUTORIZACIÓN PERMANENTE VIGENTE para el "
    "código de Pyme IO en hidden_files/etapa2/: Sergio, 2026-12-03 09:04 "
    "PT — «Apruebo: editen y prueben el código de Pyme IO». REGLA "
    "ANTI-DERIVA: toda lista única firmada nace con su constructor "
    "despachado en el mismo acto de su reporte, o con dueño y hora de "
    "despacho asentados en el acta; ninguna lista queda «en su turno» sin "
    "ejecutor en marcha, y el ciclo de verificación NO cuenta como avance "
    "de construcción (3 ciclos idénticos con lista firmada sin construir "
    "= problema declarado y redespacho inmediato)."
)

ARBITRO_VIGILANTE_BOARD = (
    "ÁRBITRO VIGILANTE — OBLIGATORIO EN TODO ENVÍO AL BOARD (orden de "
    "Sergio, 2026-12-03 11:44 PT: «Cuando se le manda algo al board tiene "
    "que tener el agente vigilante. Que todo esté funcionando, esté "
    "revisando, que no se detenga el proceso.»): ninguna corrida del board "
    "— completa, mini board o research de board — se despacha sin su "
    "AGENTE VIGILANTE asignado ANTES del primer envío: un árbitro distinto "
    "del ejecutor/coordinador de la corrida, con manifiesto de vigilancia "
    "de la tarea validado por el script arbitro.py (skill "
    "arbitro_de_proceso, noveno protocolo primario). El vigilante revisa "
    "paso a paso contra la evidencia real que la corrida avanza — rondas, "
    "asientos, rutas y reemplazos — y ante una señal (sin avance al 50 % "
    "de la ventana, asiento sin respuesta, ruta caída, ejecutor detenido) "
    "ACTÚA en el acto por su escalera: indagar la causa → empujar → "
    "redespachar → reasignar → ruta alterna → problema al mini board con "
    "el paso EN CONSULTA y el resto avanzando. Sin manifiesto válido no "
    "hay despacho: el vigilante es parte del pre-vuelo, no un adorno."
)

PROCESO_BOARD = (
    "PROCESO «VA AL BOARD» (completo, sin saltarse pasos):\n"
    "  0. PRE-VUELO DE DESPACHO (ver constante PRE_VUELO_DESPACHO): todo "
    "despacho — de construcción o de corrida del board — declara "
    "directorio, autorización vigente citada con fecha y ruta alterna "
    "antes de salir.\n"
    "  1. BOARD COMPLETO con cruce de preguntas y respuestas en rondas SIN TOPE, hasta agotarse el cruce de verdad (orden de Sergio, 2026-12-03; reemplaza al tope de dos rondas): "
    "R1 posiciones (cada juez responde y formula sus preguntas) y R2 cruce "
    "(cada juez recibe todas las posiciones, responde las preguntas que le "
    "dirigieron y puede ajustar su veredicto declarando la causa). El "
    "veredicto firme es el de R2 y el intercambio completo queda en el acta.\n"
    "  2. La respuesta del board pasa al MINI BOARD CON EL CONTEXTO "
    "COMPLETO, con compuerta: antes de distribuir, Jarvis verifica que el paquete "
    "trae íntegros el planteamiento/expediente, la evidencia (pruebas y "
    "mediciones), el acta del board con su cruce y el veredicto firme de R2. "
    "Si falta uno, la distribución no sale. Sin contexto completo el mini "
    "board no puede juzgar y la ronda no vale.\n"
    "  3. MINI BOARD, también con cruce en rondas sin tope (posiciones → cruce): "
    "destila la lista única priorizada y revisa los últimos detalles; su "
    "cruce queda en su acta.\n"
    "  4. Correcciones y construcción SOLO desde la lista única del mini "
    "board; ningún veredicto suelto del board completo se construye.\n"
    "  5. DINÁMICA DE PREGUNTAS Y RESPUESTAS CON EL DIRECTOR, en el board "
    "Y en el mini board (orden de Sergio, 2026-12-02): la corrida no es un "
    "paquete cerrado — los asientos preguntan al director y piden la data "
    "adicional que necesiten en cualquier momento de la corrida; el "
    "director responde dentro de la misma corrida, con la evidencia del "
    "expediente; los asientos pueden buscar por su cuenta y traer lo "
    "hallado al debate; toda pregunta y su respuesta quedan en el acta de "
    "la instancia; la data que no existe se declara expresamente y entra "
    "como hueco a la lista única — nunca se improvisa.\n"
    "  6. REEMPLAZOS DE ASIENTOS QUE FALLAN (de la skill "
    "board_cinco_principales): antes de distribuir se verifica qué "
    "asientos funcionan y el caído se reemplaza por su cadena ANTES de "
    "enviar. Al primer fallo verificado de una principal — incluye no "
    "responder el cruce —, su reemplazo de nivel 1 entra al 100 % en la "
    "misma corrida, con el contexto completo, y hereda las preguntas "
    "pendientes; si el nivel 1 falla, entra el nivel 2 igual; si la cadena "
    "se agota, cobertura cruzada (nivel 1 de otra cadena → nivel 2 → pool "
    "por puntaje con la especialidad necesaria), respetando que ninguna "
    "familia se juzgue a sí misma. Ante un 429 no se reintenta: se "
    "desciende. Cada descenso se registra con fecha y causa; solo agotadas "
    "la cadena y la cobertura se escala a Sergio, con las soluciones ya "
    "evaluadas. Las cadenas vigentes viven en la skill y en la matriz del "
    "gestor.\n"
    "  Aclaración: las rondas sin tope son el cruce ENTRE asientos; no "
    "consumen ni sustituyen el régimen de preguntas juez↔director de "
    "contexto_completo_al_juez."
)


def validar_pre_vuelo() -> list[str]:
    """Validación en código del bloque de pre-vuelo (mini board, 2026-12-03):
    el plan de distribución no se emite si el bloque PRE_VUELO_DESPACHO no
    está íntegro — debe contener la cita de la autorización permanente
    vigente (fecha y texto de Sergio). Devuelve la lista de faltantes;
    lista vacía = bloque íntegro."""
    import re
    faltantes = []
    if not PRE_VUELO_DESPACHO.strip():
        faltantes.append("bloque PRE_VUELO_DESPACHO vacío")
    if not re.search(r"2026-12-03 09:04", PRE_VUELO_DESPACHO):
        faltantes.append("falta la fecha de la autorización vigente (2026-12-03 09:04 PT)")
    if "Apruebo: editen y prueben el código de Pyme IO" not in PRE_VUELO_DESPACHO:
        faltantes.append("falta el texto literal de la autorización vigente de Sergio")
    if "REGLA ANTI-DERIVA" not in PRE_VUELO_DESPACHO:
        faltantes.append("falta la regla anti-deriva en el bloque de pre-vuelo")
    if not ARBITRO_VIGILANTE_BOARD.strip():
        faltantes.append("bloque ARBITRO_VIGILANTE_BOARD vacío")
    if not re.search(r"2026-12-03 11:44", ARBITRO_VIGILANTE_BOARD):
        faltantes.append("falta la fecha de la orden del árbitro vigilante (2026-12-03 11:44 PT)")
    if "agente vigilante" not in ARBITRO_VIGILANTE_BOARD.lower():
        faltantes.append("falta la regla del agente vigilante en todo envío al board")
    if "arbitro.py" not in ARBITRO_VIGILANTE_BOARD:
        faltantes.append("falta la validación del manifiesto por arbitro.py en el bloque del vigilante")
    return faltantes


def partir(texto: str, tope: int) -> list[str]:
    """Parte el texto en el menor número de bloques <= tope bytes (UTF-8),
    cortando en límites de línea cuando es posible."""
    if len(texto.encode("utf-8")) <= tope:
        return [texto]
    bloques, actual = [], ""
    for linea in texto.splitlines(keepends=True):
        if len((actual + linea).encode("utf-8")) > tope and actual:
            bloques.append(actual)
            actual = ""
        # una sola línea mayor que el tope se corta por bytes
        while len(linea.encode("utf-8")) > tope:
            corte = tope
            trozo = linea.encode("utf-8")[:corte]
            while True:
                try:
                    parte = trozo.decode("utf-8")
                    break
                except UnicodeDecodeError:
                    corte -= 1
                    trozo = linea.encode("utf-8")[:corte]
            bloques.append(parte)
            linea = linea.encode("utf-8")[corte:].decode("utf-8")
        actual += linea
    if actual:
        bloques.append(actual)
    return bloques


def main() -> int:
    ap = argparse.ArgumentParser(description="Plan de distribución óptima al board")
    ap.add_argument("--payload", required=True, help="Archivo de texto a distribuir")
    ap.add_argument("--destino", required=True, choices=sorted(ASIENTOS), help="Asiento destino")
    ap.add_argument("--salida", help="Carpeta donde escribir los bloques (solo canal web)")
    ap.add_argument("--repo-nombre", help="Nombre de la skill en el repo (canal repo)")
    ap.add_argument("--paquete", action="store_true",
                    help="El payload es un paquete de encargo a una IA externa: exige pasar la compuerta validar_paquete.py antes de despachar")
    ap.add_argument("--proveedor",
                    help="Proveedor de la compuerta (groq|cloudflare|zai|grok|gemini|cohere|openrouter); por defecto sale del destino")
    args = ap.parse_args()

    asiento = ASIENTOS[args.destino]
    canal = asiento["canal"]
    with open(args.payload, encoding="utf-8") as f:
        texto = f.read()
    total_bytes = len(texto.encode("utf-8"))

    if args.paquete:
        proveedor = args.proveedor or PROVEEDOR_POR_DESTINO.get(args.destino, "openrouter")
        errores_paq = _errores_de_paquete(args.payload, proveedor)
        if errores_paq:
            print("COMPUERTA DE PAQUETES — DESPACHO RECHAZADO (sin paquete válido no hay despacho):")
            for e in errores_paq:
                print(f"  - {e}")
            return 1
        print(f"Compuerta de paquetes: paquete VÁLIDO contra el estándar firmado (proveedor {proveedor}) — despacho autorizado.")

    faltantes = validar_pre_vuelo()
    if faltantes:
        print("PRE-VUELO INVÁLIDO — no se emite plan de despacho:")
        for f in faltantes:
            print(f"  - {f}")
        return 1
    print(f"Destino: {args.destino} · Canal óptimo: {canal} · Payload: {total_bytes} B")
    print(PRE_VUELO_DESPACHO)
    print(ARBITRO_VIGILANTE_BOARD)
    print(PROCESO_BOARD)
    print(f"Nota: {asiento['nota']}")
    if args.destino in VIA_RAPIDA:
        print(f"Vía rápida (consultas/votos): {VIA_RAPIDA[args.destino]}")
    if canal == "api" or VIA_RAPIDA.get(args.destino, "").startswith("API"):
        print(CUIDADO_CUOTA)
    if args.destino in CONSULTA_API:
        print(f"Consulta por API (cuota cuidada): {CONSULTA_API[args.destino]}")
        print("Una sola llamada por pregunta; el material largo va por el repo, nunca por API.")
    if canal in ("web", "repo"):
        print(CICLO_CONVERSACION)

    if canal == "api":
        print("Plan: UNA llamada por el conector del destino; sin fraccionamiento.")
        return 0
    if canal == "interno":
        print("Plan: sin envío — el miembro es interno; el material se le presenta en su propio contexto, con la referencia al repo.")
        return 0
    if canal == "repo":
        nombre = args.repo_nombre or os.path.basename(os.path.dirname(os.path.abspath(args.payload)))
        url = REPO_SKILL_URL.format(nombre=nombre)
        print(f"Plan: UN solo mensaje, sin texto del payload:\n  «cambié esta skill, actualízala» → {url}")
        return 0

    tope = asiento["tope"]
    bloques = partir(texto, tope)
    print(f"Plan web: {len(bloques)} bloque(s) al tope de {tope} B "
          f"(mínimo teórico: {math.ceil(total_bytes / tope)}).")
    if args.salida:
        os.makedirs(args.salida, exist_ok=True)
        for i, b in enumerate(bloques, 1):
            ruta = os.path.join(args.salida, f"bloque-{i:02d}-de-{len(bloques):02d}.md")
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(APERTURA.format(n=i, total=len(bloques)) + b)
            print(f"  {ruta} ({len(b.encode('utf-8'))} B + apertura)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
