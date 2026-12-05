#!/usr/bin/env python3
"""
validar_paquete.py — Validador-armador de paquetes de prompt.
Estándar: LISTA ÚNICA firmada por el mini board del board «Prompts de altísima
calidad» (2026-12-03/04), enmienda de la skill `contexto_completo_prompts`.

Comprueba MECÁNICAMENTE un paquete antes de despachar (S25: MODO PAQUETE) y,
con --modo acuse, la respuesta de fase 1 / la autoverificación de la entrega
(MODO ACUSE: sus faltas son AVISO sobre la respuesta, nunca rechazo del paquete).

Sin paquete válido RECHAZA el despacho: exit != 0.
Principio S27: rechaza solo lo mecánicamente decidible; el fondo va a AVISO.

Uso:
  python3 validar_paquete.py paquete.md --proveedor groq
  python3 validar_paquete.py paquete.md --proveedor gemini --modo paquete
  python3 validar_paquete.py respuesta.md --modo acuse

Proveedores y topes (bytes): groq 23000 · cloudflare 28000 · zai 28000 ·
grok 30000 · gemini 60000 · cohere 60000 · openrouter 60000.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANEXO_ADJETIVOS = HERE / "adjetivos.json"          # S26: anexo versionado
REGISTRO_PLANTILLAS = HERE / "plantillas.json"      # S9/T2: registro de versiones

TOPES = {"groq": 23000, "cloudflare": 28000, "zai": 28000, "grok": 30000,
         "gemini": 60000, "cohere": 60000, "openrouter": 60000}

# S1: tabla de equivalencia cerrada pieza <-> marcadores de sección (M2)
PIEZAS = {
    "1 rol y destinatario":        ["ROL:", "DESTINATARIO:"],
    "2 entregable y vara":         ["ENTREGABLE:"],
    "3 contexto completo":         ["CONTEXTO:"],
    "4 materiales de referencia":  ["MATERIALES:", "REFERENCIAS:"],
    "5 especificación completa":   ["ESPECIFICACIÓN:", "SPEC:"],
    "6 prohibiciones":             ["PROHIBICIONES:"],
    "7 insumos íntegros":          ["INSUMOS:"],
    "8 vara de calidad (criterio)":["CRITERIO DE ÉXITO:", "CRITERIO:"],
    "9 formato de entrega/acuse":  ["FORMATO DE ENTREGA:", "ACUSE:"],
    "10 intentado y rechazado":    ["INTENTADO Y RECHAZADO:", "RECHAZADOS:"],
}
ETIQUETAS_XML = ["instrucciones", "documentos", "ejemplos", "consulta",
                 "contexto", "restricciones", "formato"]
REGIMENES = ["RÉGIMEN CERRADO", "RÉGIMEN ABIERTO DECLARADO",
             "RÉGIMEN DE HERRAMIENTAS"]
EJES = ["Exactitud", "Completitud", "Formato", "Tono", "Supuestos"]  # S24
UNIDADES = (r"(?:s|ms|segundos?|palabras|caracteres|tokens|%|ítems|planos|"
            r"KB|MB|B|veces|rondas|pasos|frases|secciones|planos)")

errores, avisos = [], []


def err(check, msg):
    errores.append(f"[{check}] {msg}")


def warn(check, msg):
    avisos.append(f"[{check}] AVISO: {msg}")


def magnitud(linea):
    """S2: definición operativa de magnitud comprobable."""
    if re.search(r"\d+(?:[.,]\d+)?\s*" + UNIDADES + r"\b", linea):
        return True
    if re.search(r"(?:≤|≥|<|>|=|±)\s*\d", linea):
        return True
    if re.search(r"#[0-9A-Fa-f]{6}\b", linea):
        return True
    if re.search(r"(?:presencia de:|ausencia de:)\s*\S+", linea, re.I):
        return True
    return False


def seccion(texto, nombres):
    """Devuelve el bloque desde el primer marcador hasta el siguiente marcador conocido."""
    marcadores = sorted({m for v in PIEZAS.values() for m in v} |
                        {"AUTOVERIFICACIÓN:", "PLAN DE ITERACIÓN:", "RECAP:",
                         "FICHA M5:", "CAMPOS DE VIDEO:"})
    ini = None
    for n in nombres:
        i = texto.find(n)
        if i >= 0 and (ini is None or i < ini):
            ini = i
    if ini is None:
        return None
    fin = len(texto)
    for m in marcadores:
        j = texto.find(m, ini + 1)
        if 0 <= j < fin:
            fin = j
    return texto[ini:fin]


def validar_paquete(texto, proveedor):
    lineas = texto.splitlines()
    # ---------- S1: las 10 piezas ----------
    for pieza, marcas in PIEZAS.items():
        if not any(m in texto for m in marcas):
            err("S1", f"falta la pieza «{pieza}» (marcador: {' o '.join(marcas)})")
    # ---------- S2: criterio de éxito con magnitud + método ----------
    sec = seccion(texto, PIEZAS["8 vara de calidad (criterio)"]) or ""
    if sec:
        if not any(magnitud(l) for l in sec.splitlines()):
            err("S2", "el criterio de éxito no contiene ninguna magnitud comprobable")
        if not re.search(r"(MÉTODO|COMPROBACIÓN|VERIFICACIÓN)\s*:", sec):
            err("S2", "el criterio de éxito no nombra su método de comprobación")
    # ---------- S3: un entregable o cadena ----------
    n_ent = len(re.findall(r"^ENTREGABLE:", texto, re.M))
    cadena = re.findall(r"^CADENA: paso (\d+) de (\d+)", texto, re.M)
    if cadena:
        n = int(cadena[0][1])
        if n_ent != n:
            err("S3", f"cadena de {n} pasos pero {n_ent} líneas ENTREGABLE:")
    elif n_ent == 0:
        err("S3", "no hay línea «ENTREGABLE:» (ausencia del marcador = rechazo)")
    elif n_ent > 1:
        warn("S27", f"{n_ent} líneas ENTREGABLE: sin declaración de cadena; "
                     "si son 2 entregables, el fondo lo juzga el árbitro")
    # ---------- S4: delimitación única + orden + recap ----------
    sin_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    usa_xml = any(f"<{t}>" in sin_codigo for t in ETIQUETAS_XML)
    usa_md = bool(re.search(r"^#{1,2} ", sin_codigo, re.M))
    if usa_xml and usa_md:
        err("S4", "delimitación mezclada: etiquetas XML y encabezados Markdown "
                  "de nivel 1-2 en el mismo paquete")
    orden = ["ENTREGABLE:", "CONTEXTO:", "MATERIALES:", "EJEMPLO 1",
             "RECAP:"]
    pos = [texto.find(m) for m in orden]
    pos_ok = [p for p in pos if p >= 0]
    if pos_ok != sorted(pos_ok):
        warn("S27", "el orden de bloques se desvía del orden de la regla 3")
    palabras = len(texto.split())
    tokens_est = len(texto) // 4
    largo = palabras >= 4000 or tokens_est > 20000            # umbral D8
    piso = "PISO 3-MIN:" in texto
    if piso and not re.search(r"PISO 3-MIN:\s*\S+", texto):
        err("C1/S4", "piso 3-MIN declarado sin motivo tras la cadena literal")
    if largo and not piso and "RECAP:" not in texto:
        err("S4", "contexto largo (umbral D8) sin bloque «RECAP:» final")
    # ---------- S5 + S28 + S23: régimen, referencias, citas ----------
    regimen = next((r for r in REGIMENES if r in texto), None)
    if not regimen:
        err("S5", "régimen de conocimiento no declarado en ninguna de las 3 "
                  "formas literales de la regla 7")
    n_docs = len(re.findall(r"^DOCUMENTO:", texto, re.M))
    if regimen == "RÉGIMEN CERRADO" and n_docs == 0:
        err("S28", "RÉGIMEN CERRADO sin ningún documento en referencias (T1)")
    for l in lineas:
        if l.startswith("CITA:"):
            if not re.search(r'"[^"]{3,}"', l):
                err("S23", f"cita sin fragmento literal entrecomillado: {l[:60]}")
            if re.search(r"(docid|línea \d+)\s*$", l):
                err("S23", f"cita que consiste solo en docid/línea: {l[:60]}")
    # ---------- S6: ejemplos 2-5, caso borde, o exención ----------
    if re.search(r"EXENCIÓN EJEMPLOS: \((i|ii)\)", texto):
        pass
    else:
        n_ej = len(re.findall(r"^EJEMPLO \d+:", texto, re.M))
        if not (2 <= n_ej <= 5):
            err("S6", f"ejemplos: {n_ej} pares (deben ser 2-5) o exención "
                      "declarada (i)/(ii)")
        if "CASO BORDE:" not in texto:
            err("S6", "ningún ejemplo marcado «CASO BORDE:»")
        etiquetas = re.findall(r"^EJEMPLO \d+: \[([^\]]+)\]", texto, re.M)
        if etiquetas and len(set(etiquetas)) > 1:
            warn("S27", "etiquetado de ejemplos no idéntico entre pares (S6/S27)")
    # ---------- S7: adjetivos sin traducción (anexo S26) ----------
    adjetivos = []
    if ANEXO_ADJETIVOS.exists():
        adjetivos = json.loads(ANEXO_ADJETIVOS.read_text(encoding="utf-8"))["adjetivos"]
    sec_res = seccion(texto, PIEZAS["6 prohibiciones"]) or ""
    for l in sec_res.splitlines():
        for adj in adjetivos:
            if re.search(rf"\b{adj}\b", l, re.I) and not magnitud(l) \
               and '"' not in l:
                err("S7", f"adjetivo «{adj}» sin traducción medible en: {l[:60]}")
    # ---------- S8/S22: huecos ficha M5 = líneas DATO NO DEFINIDO ----------
    m = re.search(r"^HUECOS:\s*(\d+)", texto, re.M)
    n_ddn = len(re.findall(r"^DATO NO DEFINIDO: \[[^\]]+\]", texto, re.M))
    if m is None:
        err("S8/S22", "la ficha M5 no declara «HUECOS: N»")
    elif int(m.group(1)) != n_ddn:
        err("S8/S22", f"ficha M5 declara {m.group(1)} huecos pero hay "
                      f"{n_ddn} líneas «DATO NO DEFINIDO: [nombre]»")
    # ---------- S9: acuse o fase única con plantilla registrada ----------
    if "FASE ÚNICA" in texto:
        pid = re.search(r"PLANTILLA:\s*(\S+ v\d+)", texto)
        registro = {}
        if REGISTRO_PLANTILLAS.exists():
            registro = json.loads(REGISTRO_PLANTILLAS.read_text(encoding="utf-8"))
        if not pid:
            err("S9", "«FASE ÚNICA» sin cadena «PLANTILLA: <nombre> v<n>» (T2)")
        elif pid.group(1) not in registro:
            err("S9", f"plantilla «{pid.group(1)}» no existe en el registro "
                      "de versiones (T2)")
    elif "ACUSE:" not in texto:
        err("S9", "sin formato de acuse (regla 10) ni exención «FASE ÚNICA»")
    # ---------- S10 + S24: autoverificación y sus 5 ejes ----------
    sec_auto = seccion(texto, ["AUTOVERIFICACIÓN:"]) or ""
    if not sec_auto:
        err("S10", "falta la instrucción de autoverificación al cierre")
    else:
        items = re.findall(r"^\d+\.", sec_auto, re.M)
        if len(items) > 7:
            err("S10", f"checklist de autoverificación con {len(items)} ítems (>7)")
        faltan = [e for e in EJES if e not in sec_auto]
        if faltan:
            err("S24", f"la autoverificación no nombra los ejes: {', '.join(faltan)}")
    # ---------- S11 + S20: iteración y altitud ----------
    sec_plan = seccion(texto, ["PLAN DE ITERACIÓN:"]) or ""
    for campo in ["RONDAS:", "UNIDAD DE CAMBIO:", "REGISTRO:"]:
        if campo not in sec_plan:
            err("S11", f"plan de iteración sin campo «{campo}»")
    n_alt = len(re.findall(r"^ALTITUD:", texto, re.M))
    if n_alt == 0:
        err("S11/S20", "altitud no declarada (regla 12)")
    if cadena and n_alt < int(cadena[0][1]):
        err("S20", "cadena con menos declaraciones de altitud que pasos")
    # ---------- S12: tamaño / partición ----------
    size = len(texto.encode("utf-8"))
    tope = TOPES[proveedor]
    if size > tope:
        bloques = [int(x) for x in re.findall(r"^BLOQUE (\d+) de \d+", texto, re.M)]
        if not bloques or bloques != list(range(1, len(bloques) + 1)):
            err("S12", f"tamaño {size} B > tope {proveedor} {tope} B y la "
                       "partición no es numeración consecutiva 1..N")
    # ---------- S14: duplicación de críticas en el recap ----------
    if largo and not piso and "RECAP:" in texto:
        recap = texto.split("RECAP:", 1)[1]
        norm = lambda s: re.sub(r"\s+", " ", s).strip()
        for l in lineas:
            if l.startswith("CRÍTICA:") and norm(l) not in norm(recap):
                err("S14", f"línea crítica ausente del recap: {l[:60]}")
    # ---------- S16: referencias con 2 listas ----------
    if "SIN REFERENCIAS" not in texto:
        for marca in ["SE TOMA:", "DIFIERE:"]:
            mm = re.search(rf"^{marca}\n((?:\d+\. .*\n?)+)", texto, re.M)
            if not mm or len(re.findall(r"^\d+\.", mm.group(1), re.M)) < 2:
                err("S16", f"lista «{marca}» ausente o con menos de 2 ítems")
    # ---------- S17: cláusula de parada M11 ----------
    n_clau = texto.count("Si dos instrucciones de este paquete se contradicen")
    if n_clau != 1:
        err("S17", f"cláusula de parada M11 presente {n_clau} veces (debe ser 1)")
    # ---------- S18: topes con descomposición ----------
    for i, l in enumerate(lineas):
        if re.search(r"≤\s*\d+\s*(palabras|caracteres)", l) and "DESCOMPOSICIÓN:" not in l:
            sig = lineas[i + 1] if i + 1 < len(lineas) else ""
            if not sig.startswith("DESCOMPOSICIÓN:"):
                err("S18", f"tope de longitud sin «DESCOMPOSICIÓN:»: {l[:60]}")
    # ---------- S19: bloques reutilizables versionados ----------
    for l in lineas:
        if l.startswith("REUTILIZABLE:"):
            pass
    for bloque in re.split(r"\n(?=REUTILIZABLE:)", texto):
        if bloque.startswith("REUTILIZABLE:"):
            if "VERSIÓN:" not in bloque or not ("HASH:" in bloque or "FECHA:" in bloque):
                err("S19", "bloque reutilizable sin «VERSIÓN:» + HASH:/FECHA:")
    # ---------- S21: porqués <= 25 palabras ----------
    for l in lineas:
        if l.startswith("PORQUÉ:") and len(l.split(":", 1)[1].split()) > 25:
            err("S21", f"porqué de más de 25 palabras: {l[:60]}")
    # ---------- S29: encabezado PROBLEMA + SOLUCIÓN QUE SE ESPERA ----------
    # Orden de Sergio, 2026-12-04: toda consulta a un board, board interno o
    # mini board abre declarando el problema y la solución que se espera de
    # su respuesta. Mecánicamente decidible: presencia de ambos marcadores.
    if not re.search(r"^PROBLEMA:", texto, re.M):
        err("S29", "falta el encabezado «PROBLEMA:» (orden de Sergio 2026-12-04)")
    if not re.search(r"^SOLUCI[OÓ]N QUE SE ESPERA:", texto, re.M):
        err("S29", "falta el encabezado «SOLUCIÓN QUE SE ESPERA:» (orden de Sergio 2026-12-04)")
    # ---------- S13: video ----------
    if re.search(r"^TIPO:\s*VIDEO", texto, re.M):
        validar_video(texto)


def validar_video(texto):
    for n in range(1, 16):
        m = re.search(rf"^CAMPO {n}:.*$", texto, re.M)
        if not m:
            err("S13", f"falta el CAMPO {n} del estándar de video")
        elif "NO APLICA:" in m.group(0):
            motivo = m.group(0).split("NO APLICA:", 1)[1]
            if len(motivo.split()) > 10:
                err("S13", f"CAMPO {n}: motivo de «no aplica» de más de 10 palabras")
    total = re.search(r"DURACIÓN TOTAL:\s*(\d+)\s*s", texto)
    planos = [int(x) for x in re.findall(r"PLANO \d+\s*=\s*(\d+)\s*s", texto)]
    if total and planos and abs(sum(planos) - int(total.group(1))) > 2:
        err("S13", f"suma de planos {sum(planos)} s != duración total "
                   f"{total.group(1)} s (tolerancia ±2 s)")
    logline = re.search(r"^LOGLINE:.*$", texto, re.M)
    if logline and len(logline.group(0).split(":", 1)[1].split()) > 30:
        err("S13", "logline de más de 30 palabras")
    aud = re.search(r"^AUDIENCIA:.*$", texto, re.M)
    if aud and len(aud.group(0).split(":", 1)[1].split()) > 15:
        err("S13", "audiencia de más de 15 palabras")
    c12 = re.search(r"^CAMPO 12:.*$", texto, re.M)
    if c12 and "sin texto en pantalla" not in c12.group(0) \
       and '"' not in c12.group(0):
        err("S13", "campo 12 sin «sin texto en pantalla» ni texto entrecomillado")
    c15 = re.search(r"^CAMPO 15:\n((?:\d+\. .*\n?)+)", texto, re.M)
    if c15 and len(re.findall(r"^\d+\.", c15.group(1), re.M)) > 7:
        err("S13", "campo 15 con más de 7 ítems numerados")


def validar_acuse(texto):
    """MODO ACUSE (S25): comprueba la respuesta; todo es AVISO, nunca rechazo."""
    for marca in ["ACUSE", "REFORMULACIÓN", "HUECOS"]:
        if marca not in texto:
            warn("S25", f"la respuesta no contiene la sección «{marca}» de la fase 1")
    if "AUTOVERIFICACIÓN" not in texto:
        warn("S25", "la respuesta no trae la autoverificación ejecutada (regla 8)")


def main():
    args = sys.argv[1:]
    if not args:
        print("uso: validar_paquete.py <archivo> [--proveedor X] [--modo paquete|acuse]")
        return 2
    ruta = Path(args[0])
    proveedor, modo = "gemini", "paquete"
    for i, a in enumerate(args):
        if a == "--proveedor":
            proveedor = args[i + 1]
        if a == "--modo":
            modo = args[i + 1]
    if proveedor not in TOPES:
        print(f"proveedor desconocido: {proveedor} (válidos: {', '.join(TOPES)})")
        return 2
    texto = ruta.read_text(encoding="utf-8")
    if modo == "acuse":
        validar_acuse(texto)
    else:
        validar_paquete(texto, proveedor)
    for a in avisos:
        print(a)
    if errores:
        for e in errores:
            print(f"RECHAZO {e}")
        print(f"RESULTADO: RECHAZADO — {len(errores)} error(es), "
              f"{len(avisos)} aviso(s). Despacho bloqueado.")
        return 1
    print(f"RESULTADO: VÁLIDO — 0 errores, {len(avisos)} aviso(s). "
          f"Modo {modo}, proveedor {proveedor}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
