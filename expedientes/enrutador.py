#!/usr/bin/env python3
"""Enrutador híbrido de la casa — la lógica de la puerta única, en código.

Ejecuta los pasos 2–4 del flujo de enrutamiento híbrido v1 sobre la tabla de
asientos (foto fechada de la matriz del gestor) y devuelve la ruta declarada:
primario + contingencias + presupuesto, o el estado terminal que corresponda
(directa / scripts / interna / diferida).

Uso:
  python3 enrutador.py peticion.json          # una petición (JSON) -> ruta (JSON)
  python3 enrutador.py -                      # la petición llega por stdin
  python3 enrutador.py --test                 # autoprueba de la lógica
  python3 enrutador.py --cerrar-corrida ID [--medir ARCHIVO ...] [--tokens-reales N]
                                              # cierre K11: anota tokens_reales
                                              # en la línea de la corrida

Petición (JSON):
  {"trivial": bool, "mecanica": bool, "funcion": "arbitraje-1"|"investigacion"|...,
   "modalidad": "texto"|"vision", "datos_sensibles": bool,
   "nivel_minimo": "N1"|"N2"|"N3", "presupuesto_req": int (opcional),
   "familia_excluida": "openai"|... (independencia del árbitro, opcional),
   "asignar": bool (opcional) — si es true, tras declarar la ruta la puerta
   invoca al decisor K11 (decisor.py) y SU asignación gobierna el recurso;
   requiere "tarea" (texto) y "timer_segundos" (K12: sin timer no hay
   asignación); admite además "corrida", "skill_rectora" y "uso"}

Reglas duras que el código hace cumplir (protocolo de puerta única v1,
con los ajustes B1–B8 del juicio del 2026-12-04):
  - orden único de compuertas: datos sensibles -> interna; trivial -> directa;
    mecánica -> scripts; recién entonces se rutea.
  - salud denegadora por defecto: solo «operativo» y «operativo-restringido»
    son ruta; bloqueado, no verificado o no reconocido jamás es ruta — y la
    frontera pasa por la misma compuerta de salud.
  - la función manda (cadena v4 si existe); el puntaje desempata.
  - nivel mínimo y familia excluida son intocables también en el relevo.
  - presupuesto: se declara el pedido y se contrasta contra la cuota aplicable
    (con unidad y fuente) — la puerta declara y contrasta, NO reserva cuota.
  - entrada inválida -> JSON de error propio, nunca un traceback.
  - sin elegible válido -> diferida que cita la escalera de contingencia,
    nunca silencio ni una hora de reintento como plan terminal.
"""
import json
import re
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TABLA = AQUI / "enrutador-asientos.json"
MEDIDOR = AQUI / "medidor.py"

# K11 — el decisor y su registro (spec del sistema de IAs y conectores, §3–§4):
# la puerta clasifica; el decisor asigna DESPUÉS, sobre la matriz viva.
DECISOR = Path.home() / "workspace/decisor-ias/decisor.py"
REGISTRO_DECISOR = Path.home() / "workspace/decisor-ias/registro.jsonl"

NIVEL_ORDEN = {"N1": 1, "N2": 2, "N3": 3}
SALUDES_RUTA = ("operativo", "operativo-restringido")
FAMILIA = {
    "chatgpt": "openai", "deepseek": "deepseek", "gemini": "google",
    "muse": "meta", "minimax": "minimax", "groq": "groq",
    "cohere": "cohere", "notebooklm": "google", "perplexity": "perplexity",
    "claude": "anthropic", "mistral": "mistral", "grok": "xai",
}


def nivel_de(puntaje):
    if puntaje >= 8.0:
        return "N1"
    if puntaje >= 6.0:
        return "N2"
    return "N3"


def cargar_tabla():
    return json.loads(TABLA.read_text(encoding="utf-8"))


def aviso_foto(tabla):
    """B6 — la foto de asientos vieja avisa: más de 7 días, verificar en vivo."""
    f = tabla.get("fecha_foto")
    try:
        edad = (date.today() - datetime.strptime(f, "%Y-%m-%d").date()).days
    except (TypeError, ValueError):
        return ("foto de asientos sin fecha legible: verificar en vivo contra "
                "la matriz del gestor antes de afirmar la ruta")
    if edad > 7:
        return (f"foto de asientos del {f} ({edad} días): supera los 7 días — "
                "verificar en vivo contra la matriz del gestor antes de afirmar la ruta")
    return None


def cuota_aplicable(rec):
    """B1 — la cuota que corresponde, con unidad y fuente, en este orden:
    cuota_tokens_dia -> cuota_dia -> cuota_mes. None si no hay cuota numérica."""
    if rec.get("cuota_tokens_dia") is not None:
        return {"valor": rec["cuota_tokens_dia"], "unidad": "tokens/día",
                "fuente": "cuota_tokens_dia"}
    if rec.get("cuota_dia") is not None:
        unidad = f"{rec['unidad']}/día" if rec.get("unidad") else "req/día"
        return {"valor": rec["cuota_dia"], "unidad": unidad, "fuente": "cuota_dia"}
    if rec.get("cuota_mes") is not None:
        unidad = f"{rec['unidad']}/mes" if rec.get("unidad") else "llamadas/mes"
        return {"valor": rec["cuota_mes"], "unidad": unidad, "fuente": "cuota_mes"}
    return None


def elegible(asiento, pet):
    """(ok, motivo) — elegibilidad: salud, modalidad, nivel, familia, función."""
    # B5 — salud denegadora por defecto: lo no reconocido no es ruta.
    salud = asiento.get("salud", "")
    if salud not in SALUDES_RUTA:
        return False, (f"salud: «{salud or 'sin declarar'}» no habilita ruta "
                       "(denegación por defecto: solo operativo u operativo-restringido)")
    if pet.get("modalidad") == "vision":
        mods = asiento.get("modalidad", [])
        if "vision" not in mods and "vision-web" not in mods:
            return False, "modalidad: el asiento no acepta visión (plan gratuito = solo texto)"
    if pet.get("nivel_minimo"):
        if NIVEL_ORDEN[nivel_de(asiento["puntaje"])] > NIVEL_ORDEN[pet["nivel_minimo"]]:
            return False, f"nivel: {nivel_de(asiento['puntaje'])} bajo el mínimo {pet['nivel_minimo']}"
    fam_ex = pet.get("familia_excluida")
    if fam_ex and FAMILIA.get(asiento["id"]) == fam_ex:
        return False, f"familia: {fam_ex} excluida (independencia del árbitro)"
    # La pertenencia a la cadena v4 ES la asignación de la función: quien filtra
    # por cadena no vuelve a exigir la función en la ficha del asiento.
    if not pet.get("_en_cadena") and pet["funcion"] not in asiento.get("funciones", []):
        return False, f"función: el asiento no tiene asignada «{pet['funcion']}»"
    return True, "elegible"


def elegible_frontera(rec, pet):
    """B2 — la frontera pasa por la misma compuerta de salud que los asientos."""
    salud = rec.get("salud", "")
    if salud not in SALUDES_RUTA:
        return False, (f"salud: «{salud or 'sin declarar'}» no habilita ruta "
                       "(el no verificado jamás es ruta)")
    if pet["funcion"] not in rec.get("funciones", []):
        return False, f"función: la frontera no cubre «{pet['funcion']}»"
    return True, "elegible"


def bloque_presupuesto(primario_rec, pet, avisos):
    """B1 — presupuesto honesto: pedido declarado (o null), reservado: false, y la
    cuota aplicable con unidad y fuente. La puerta declara y contrasta."""
    cuota = cuota_aplicable(primario_rec)
    pres = pet.get("presupuesto_req")
    if cuota is None:
        avisos.append("el primario no declara cuota numérica en la tabla: el "
                      "presupuesto se declara sin contraste posible contra cuota")
    if pres is None:
        avisos.append("sin presupuesto declarado (protocolo art. 7): la petición "
                      "no trae presupuesto_req que contrastar")
    elif cuota is not None and pres > cuota["valor"]:
        avisos.append(f"presupuesto pedido ({pres}) supera la cuota aplicable del "
                      f"primario ({cuota['valor']} {cuota['unidad']}, fuente "
                      f"{cuota['fuente']}): contraste en contra — la puerta declara "
                      "y contrasta, no reserva ni descuenta cuota")
    return {"pedido": pres, "declarado": pres is not None, "reservado": False,
            "cuota_aplicable": cuota}


# --- K11: asignación por el decisor, después de la clasificación -------------

MAPA_FUNCION_DECISOR = {
    "investigacion": "research", "research-fuentes": "research",
    "auditoria": "auditoria", "auditoria-adversarial": "auditoria",
    "vision": "vision", "caza": "caza", "extraccion": "extraccion",
    "construccion": "codigo", "consulta-corta": "texto",
    "contraste": "sintesis", "razonamiento": "sintesis",
    "voto": "arbitraje", "arbitraje": "arbitraje",
    "arbitraje-articulos": "arbitraje",
}


def funcion_decisor(funcion):
    """Función del decisor K11 equivalente a la de la puerta; None si la
    función no pertenece al ámbito del decisor (p. ej. biblioteca)."""
    if funcion in MAPA_FUNCION_DECISOR:
        return MAPA_FUNCION_DECISOR[funcion]
    if funcion.startswith("arbitraje-"):
        return "arbitraje"
    return None


def asignar_con_decisor(pet, salida):
    """Invoca decisor.py con la tarea ya clasificada por la puerta y vuelca su
    asignación (primario + contingencia + timer + línea en registro.jsonl) en
    la salida. La asignación del decisor — sobre la matriz viva — gobierna el
    recurso; la ruta declarada por la puerta es la clasificación (spec §4)."""
    fd = funcion_decisor(pet["funcion"])
    if fd is None:
        salida["asignacion_decisor"] = {
            "estado": "no_aplica",
            "motivo": f"la función «{pet['funcion']}» no tiene equivalente en el "
                      "decisor K11; gobierna la ruta declarada por la puerta"}
        return
    corrida = pet.get("corrida") or datetime.now().strftime("puerta-%Y%m%dT%H%M%S")
    cmd = [sys.executable, str(DECISOR),
           "--tarea", str(pet.get("tarea") or pet["funcion"]),
           "--funcion", fd,
           "--modalidad", pet.get("modalidad") or "texto",
           "--datos", "publicos",
           "--timer-segundos", str(pet.get("timer_segundos") or 0),
           "--presupuesto-tokens", str(pet.get("presupuesto_req")
                                        or pet.get("presupuesto_tokens") or 0),
           "--corrida", corrida]
    if pet.get("nivel_minimo"):
        cmd += ["--nivel-minimo", pet["nivel_minimo"]]
    if pet.get("skill_rectora"):
        cmd += ["--skill-rectora", str(pet["skill_rectora"])]
    for u in pet.get("uso") or []:
        cmd += ["--uso", str(u)]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        salida["asignacion_decisor"] = {
            "estado": "error", "corrida": corrida,
            "motivo": f"el decisor no se pudo ejecutar: {e}"}
        return
    if p.returncode == 2:
        salida["asignacion_decisor"] = {
            "estado": "error", "corrida": corrida,
            "motivo": (p.stderr or "").strip()
                      or "el decisor rechazó la petición (K12: sin timer no hay asignación)"}
        return
    try:
        linea = json.loads(p.stdout)
    except json.JSONDecodeError:
        salida["asignacion_decisor"] = {
            "estado": "error", "corrida": corrida,
            "motivo": "la salida del decisor no fue JSON legible"}
        return
    salida["asignacion_decisor"] = {
        "corrida": linea["corrida"], "funcion_decisor": fd,
        "primario": linea["primario"], "contingencia": linea["contingencia"],
        "timer": linea["timer"], "estado": linea["estado"],
        "tokens_presupuesto": linea["tokens_presupuesto"],
        "registro": "~/workspace/decisor-ias/registro.jsonl (línea nueva del decisor)"}
    prim = (linea["primario"] or "").lower().replace("custom.", "").split(" ")[0]
    if linea["primario"] and salida.get("primario") and prim != salida["primario"]:
        salida["avisos"].append(
            "la asignación del recurso la gobierna el decisor K11 (matriz viva "
            "del gestor); la ruta declarada arriba es la clasificación de la "
            "puerta sobre su foto fechada")


def cerrar_corrida(corrida, tokens_reales=None, medir=None):
    """Cierre K11 — anota tokens_reales en la(s) línea(s) abiertas de la corrida
    en el registro del decisor y las marca «cerrada». La cifra viene de
    medidor.py (con --medir) o de --tokens-reales; sin medición, tokens_reales
    queda null y el «sin medir» se declara en el bloque «cierre» — nunca se
    inventa una cifra. tokens_reales queda numérico o null porque el
    observador lo reconcilia contra el presupuesto (spec §6d)."""
    if not REGISTRO_DECISOR.exists():
        return {"ruta": "error", "error": "error de cierre",
                "detalle": "no existe el registro del decisor"}
    lineas = [json.loads(l) for l in
              REGISTRO_DECISOR.read_text(encoding="utf-8").splitlines() if l.strip()]
    fuente = "sin medir"
    if tokens_reales is not None:
        fuente = "declarado por el ejecutor"
    elif medir:
        total, exacto = 0, True
        for ruta in medir:
            p = subprocess.run([sys.executable, str(MEDIDOR), "--archivo", ruta],
                               capture_output=True, text=True, timeout=60)
            m = re.search(r"tok[=≈](\d+)", p.stdout or "")
            if p.returncode != 0 or not m:
                return {"ruta": "error", "error": "error de cierre",
                        "detalle": f"medidor.py no midió «{ruta}»: "
                                   f"{(p.stderr or p.stdout).strip()}"}
            total += int(m.group(1))
            exacto = exacto and "(exacto)" in p.stdout
        tokens_reales = total
        fuente = f"medidor.py ({'exacto' if exacto else 'estimado chars/4'})"
    cerradas = 0
    for d in lineas:
        if d.get("corrida") == corrida and d.get("estado") not in (
                "cerrada", "cerrada_sin_funcion"):
            if tokens_reales is not None:
                d["tokens_reales"] = tokens_reales
            d["cierre"] = {"ts": datetime.now(timezone.utc).isoformat(),
                           "tokens_reales_fuente": fuente}
            d["estado"] = "cerrada"
            cerradas += 1
    if not cerradas:
        return {"ruta": "error", "error": "error de cierre",
                "detalle": f"sin líneas abiertas de la corrida «{corrida}» en el registro"}
    REGISTRO_DECISOR.write_text(
        "\n".join(json.dumps(d, ensure_ascii=False) for d in lineas) + "\n",
        encoding="utf-8")
    return {"corrida": corrida, "lineas_cerradas": cerradas,
            "tokens_reales": tokens_reales, "tokens_reales_fuente": fuente}


def enrutar(pet, tabla=None):
    # B3 — entrada inválida: error estructurado propio («error de petición»),
    # nunca traceback.
    if not isinstance(pet, dict):
        return {"ruta": "error", "error": "error de petición",
                "detalle": "la petición no es un objeto JSON"}
    tabla = tabla or cargar_tabla()
    salida = {"peticion": pet, "foto_tabla": tabla.get("fecha_foto"), "avisos": []}
    aviso = aviso_foto(tabla)
    if aviso:
        salida["avisos"].append(aviso)

    # B4 — orden único de compuertas: datos sensibles -> trivial -> mecánica -> ruteo.
    # La compuerta de datos va primera: eximir proceso no exime política de datos.
    if pet.get("datos_sensibles"):
        salida.update(ruta="interna",
                      motivo="datos sensibles (norma 16): no salen a ningún tier externo; ruta interna (Jarvis/scripts)")
        return salida
    if pet.get("trivial"):
        salida.update(ruta="directa", motivo="exención trivial: un paso y cierre inmediato")
        return salida
    if pet.get("mecanica"):
        salida.update(ruta="scripts", motivo="tarea mecánica: la absorbe la capa de scripts (CPU), sin gastar IA")
        return salida

    # B3 — validación de los campos que el ruteo necesita.
    funcion = pet.get("funcion")
    if not isinstance(funcion, str) or not funcion:
        salida.update(ruta="error", error="error de petición",
                      detalle="falta el campo «funcion» (o no es texto): sin función no hay ruteo")
        return salida
    if pet.get("nivel_minimo") and pet["nivel_minimo"] not in NIVEL_ORDEN:
        salida.update(ruta="error", error="error de petición",
                      detalle=f"nivel_minimo «{pet['nivel_minimo']}» no es válido (N1, N2 o N3)")
        return salida
    # B3 — función desconocida: no la cubre ninguna cadena, asiento ni frontera;
    # es error de petición, distinto del fallo total (función conocida sin elegibles).
    conocidas = (set(tabla.get("cadenas_arbitraje_v4", {}))
                 | {f for a in tabla["asientos"] for f in a.get("funciones", [])}
                 | {f for r in tabla.get("frontera", []) for f in r.get("funciones", [])})
    if funcion not in conocidas:
        salida.update(ruta="error", error="error de petición",
                      detalle=f"función desconocida: «{funcion}» no la cubre ninguna "
                              "cadena v4, asiento ni recurso de frontera de la tabla")
        return salida

    cadena = tabla.get("cadenas_arbitraje_v4", {}).get(funcion)
    por_id = {a["id"]: a for a in tabla["asientos"]}
    descartes = {}

    def filtrar(ids, en_cadena=False):
        ok = []
        pet_f = dict(pet, _en_cadena=True) if en_cadena else pet
        for i in ids:
            a = por_id.get(i)
            if a is None:
                descartes[i] = "no está en la tabla"
                continue
            pasa, motivo = elegible(a, pet_f)
            if pasa:
                ok.append(a)
            else:
                descartes[i] = motivo
        return ok

    if cadena:
        # La función manda: se respeta el orden de la cadena v4.
        candidatos = filtrar(cadena, en_cadena=True)
        via = "cadena v4"
    else:
        candidatos = filtrar([a["id"] for a in tabla["asientos"]])
        candidatos.sort(key=lambda a: -a["puntaje"])  # el puntaje desempata
        via = "función asignada + puntaje"

    # B2 — la frontera se enruta con la misma compuerta: resuelve las funciones
    # que ningún asiento cubre y entra como contingencia declarada en las compartidas.
    frontera_ok, descartes_frontera = [], {}
    for rec in tabla.get("frontera", []):
        pasa, motivo = elegible_frontera(rec, pet)
        if pasa:
            frontera_ok.append(rec)
        elif funcion in rec.get("funciones", []):
            descartes_frontera[rec["id"]] = motivo

    if not candidatos and not frontera_ok:
        # B7 — la diferida cita la escalera; no promete hora de reintento.
        salida.update(ruta="diferida",
                      motivo="fallo total: ningún elegible válido para la función "
                             f"«{funcion}» (se respetan nivel mínimo y familia). Rige la "
                             "escalera de contingencia (provider_quota_contingency_ladder): "
                             "buscar otra forma viva -> reemplazar al 100 % -> si no es "
                             "reemplazable, excluir y cerrar sin la función; el diferido con "
                             "reintento solo subsiste fuera de ese ámbito y con bloqueo "
                             "externo verificado y nombrado — esta salida no fija hora de "
                             "reintento como plan terminal",
                      descartes=descartes, descartes_frontera=descartes_frontera)
        return salida

    if candidatos:
        primario = candidatos[0]
        salida.update(ruta="declarada", via=via, primario=primario["id"],
                      primario_tipo="asiento",
                      nivel=nivel_de(primario["puntaje"]),
                      contingencias=[a["id"] for a in candidatos[1:3]],
                      salud_primario=primario.get("salud"))
        # B5 — todo asiento operativo-restringido que entra como primario O
        # como contingencia queda marcado en la salida.
        marcados = [a["id"] for a in candidatos[:3]
                     if a.get("salud") == "operativo-restringido"]
        if marcados:
            salida["marcados_restringido"] = marcados
        if primario.get("salud") == "operativo-restringido":
            salida["marca_salud"] = ("operativo-restringido: uso restringido "
                                     "según la matriz del gestor")
        if frontera_ok:
            salida["contingencias_frontera"] = [r["id"] for r in frontera_ok]
    else:
        primario = frontera_ok[0]
        salida.update(ruta="declarada", via="frontera (ningún asiento cubre la función)",
                      primario=primario["id"], primario_tipo="frontera", nivel=None,
                      contingencias=[],
                      contingencias_frontera=[r["id"] for r in frontera_ok[1:]],
                      salud_primario=primario.get("salud"))
        if primario.get("salud") == "operativo-restringido":
            salida["marca_salud"] = ("operativo-restringido: uso restringido "
                                     "según la matriz del gestor")
    salida["presupuesto"] = bloque_presupuesto(primario, pet, salida["avisos"])
    salida["descartes"] = descartes
    if descartes_frontera:
        salida["descartes_frontera"] = descartes_frontera
    # K11 — con la ruta declarada, si la petición pide asignación («asignar»),
    # la produce el decisor: la puerta clasifica, el decisor asigna (spec §3–§4).
    if pet.get("asignar"):
        asignar_con_decisor(pet, salida)
    return salida


CASOS = [
    ("trivial se exime", {"trivial": True, "funcion": "arbitraje-1"}, "directa"),
    ("mecánica va a scripts", {"mecanica": True, "funcion": "investigacion"}, "scripts"),
    ("datos sensibles quedan dentro", {"datos_sensibles": True, "funcion": "arbitraje-1"}, "interna"),
    ("B4: datos sensibles mandan sobre lo trivial", {"trivial": True, "datos_sensibles": True, "funcion": "arbitraje-1"}, "interna"),
    ("cadena 1 abre en Gemini", {"funcion": "arbitraje-1"}, "declarada:gemini"),
    ("cadena 5 abre en Cohere", {"funcion": "arbitraje-5"}, "declarada:cohere"),
    ("investigación por función+puntaje", {"funcion": "investigacion"}, "declarada:gemini"),
    ("biblioteca solo NotebookLM", {"funcion": "biblioteca"}, "declarada:notebooklm"),
    ("grok bloqueado nunca es ruta", {"funcion": "arbitraje-articulos"}, "diferida"),
    ("B2: lo no verificado tampoco es ruta en frontera", {"funcion": "reserva-catalogo"}, "diferida"),
    ("nivel mínimo N1 en cadena 3 difiere", {"funcion": "arbitraje-3", "nivel_minimo": "N1"}, "declarada:gemini"),
    ("familia excluida se respeta", {"funcion": "arbitraje-2", "familia_excluida": "openai"}, "declarada:gemini"),
    ("B3: petición sin «funcion» es error estructurado", {}, "error"),
    ("B3: función desconocida es error estructurado", {"funcion": "teletransporte"}, "error"),
    ("B3: nivel_minimo inválido es error estructurado", {"funcion": "investigacion", "nivel_minimo": "N9"}, "error"),
]


def _tabla_mod(**cambios):
    t = json.loads(json.dumps(cargar_tabla()))
    t.update(cambios)
    return t


CASOS_CHECK = [
    ("B2: transcripción la resuelve la frontera (Cloudflare)",
     {"funcion": "transcripcion"}, None,
     lambda r: r["ruta"] == "declarada" and r.get("primario") == "cloudflare-workers-ai"
     and r.get("primario_tipo") == "frontera"),
    ("B2: extracción la resuelve la frontera (Firecrawl)",
     {"funcion": "extraccion"}, None,
     lambda r: r["ruta"] == "declarada" and r.get("primario") == "firecrawl"
     and r.get("primario_tipo") == "frontera"),
    ("B2: caza la resuelve la frontera (Tavily)",
     {"funcion": "caza"}, None,
     lambda r: r["ruta"] == "declarada" and r.get("primario") == "tavily"
     and r.get("primario_tipo") == "frontera"),
    ("B2: la frontera entra como contingencia en función compartida (voto)",
     {"funcion": "voto"}, None,
     lambda r: r.get("primario") == "groq"
     and "openrouter-free" in r.get("contingencias_frontera", [])
     and "gemini-api-gratis" in r.get("contingencias_frontera", [])),
    ("B1: el presupuesto declara sin reservar, con cuota de tokens de Groq",
     {"funcion": "voto", "presupuesto_req": 5000}, None,
     lambda r: r["presupuesto"]["reservado"] is False
     and r["presupuesto"]["declarado"] is True
     and r["presupuesto"]["pedido"] == 5000
     and r["presupuesto"]["cuota_aplicable"] == {"valor": 200000, "unidad": "tokens/día",
                                                 "fuente": "cuota_tokens_dia"}),
    ("B1: Cohere contrasta contra su cuota mensual",
     {"funcion": "arbitraje-5", "presupuesto_req": 10}, None,
     lambda r: r["presupuesto"]["cuota_aplicable"] == {"valor": 1000, "unidad": "llamadas/mes",
                                                       "fuente": "cuota_mes"}),
    ("B1: sin cuota numérica y sin presupuesto_req, ambos avisos presentes",
     {"funcion": "arbitraje-1"}, None,
     lambda r: r["presupuesto"]["cuota_aplicable"] is None
     and r["presupuesto"]["declarado"] is False
     and r["presupuesto"]["pedido"] is None
     and any("no declara cuota numérica" in a for a in r["avisos"])
     and any("sin presupuesto declarado (protocolo art. 7)" in a for a in r["avisos"])),
    ("B5: el primario restringido (Groq) queda marcado en la salida",
     {"funcion": "voto"}, None,
     lambda r: r.get("salud_primario") == "operativo-restringido"
     and "operativo-restringido" in r.get("marca_salud", "")
     and r.get("marcados_restringido") == ["groq"]),
    ("B5: la contingencia restringida (Groq en cadena 5) también queda marcada",
     {"funcion": "arbitraje-5"}, None,
     lambda r: r.get("primario") == "cohere"
     and "groq" in r.get("contingencias", [])
     and r.get("marcados_restringido") == ["groq"]),
    ("B5: salud no reconocida deniega por defecto (Gemini fuera, entra DeepSeek)",
     {"funcion": "arbitraje-1"},
     _tabla_mod(asientos=[dict(a, salud="en-revision") if a["id"] == "gemini" else a
                          for a in cargar_tabla()["asientos"]]),
     lambda r: r.get("primario") == "deepseek"),
    ("B6: foto de más de 7 días dispara el aviso",
     {"funcion": "biblioteca"}, _tabla_mod(fecha_foto="2026-01-01"),
     lambda r: any("supera los 7 días" in a for a in r["avisos"])),
    ("B6: la foto vigente (2026-12-03) NO dispara el aviso",
     {"funcion": "biblioteca"}, None,
     lambda r: not any("supera los 7 días" in a for a in r["avisos"])),
    ("B7: la diferida cita la escalera y no fija hora de reintento",
     {"funcion": "arbitraje-articulos"}, None,
     lambda r: r["ruta"] == "diferida"
     and "escalera de contingencia" in r["motivo"]
     and "no fija hora de reintento" in r["motivo"]),
]


def casos_cli():
    """B3/B8 a nivel de proceso: stdin con «-», error sin traceback."""
    import subprocess
    exe = [sys.executable, str(Path(__file__).resolve())]
    res = []
    p = subprocess.run(exe + ["-"], input=json.dumps({"funcion": "biblioteca"}),
                       capture_output=True, text=True)
    try:
        ok = p.returncode == 0 and json.loads(p.stdout).get("primario") == "notebooklm"
    except json.JSONDecodeError:
        ok = False
    res.append(("B8: la petición por stdin («-») enruta", ok))
    p = subprocess.run(exe + ["-"], input="{}", capture_output=True, text=True)
    try:
        ok = (p.returncode == 3 and "Traceback" not in p.stderr
              and json.loads(p.stdout).get("ruta") == "error")
    except json.JSONDecodeError:
        ok = False
    res.append(("B3: petición inválida por stdin: error estructurado, exit 3, sin traceback", ok))
    p = subprocess.run(exe + ["-"], input="{no es json", capture_output=True, text=True)
    try:
        ok = (p.returncode == 3 and "Traceback" not in p.stderr
              and json.loads(p.stdout).get("error") == "error de petición")
    except json.JSONDecodeError:
        ok = False
    res.append(("B3: JSON malformado: error estructurado, exit 3, sin traceback", ok))
    return res


def autopueba():
    fallos = 0
    total = 0
    for nombre, pet, esperado in CASOS:
        total += 1
        r = enrutar(pet)
        obtenido = r["ruta"] if ":" not in esperado else f"{r['ruta']}:{r.get('primario')}"
        ok = obtenido == esperado
        fallos += 0 if ok else 1
        print(f"[{'OK' if ok else 'FALLO'}] {nombre}: {obtenido} (esperado {esperado})")
    for nombre, pet, tabla, check in CASOS_CHECK:
        total += 1
        r = enrutar(pet, tabla) if tabla else enrutar(pet)
        try:
            ok = bool(check(r))
        except Exception as e:  # la autoprueba reporta, no explota
            ok = False
            print(f"       (excepción en el check: {e})")
        fallos += 0 if ok else 1
        print(f"[{'OK' if ok else 'FALLO'}] {nombre}")
    for nombre, ok in casos_cli():
        total += 1
        fallos += 0 if ok else 1
        print(f"[{'OK' if ok else 'FALLO'}] {nombre}")
    print(f"\n{total - fallos}/{total} casos en verde")
    return 1 if fallos else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        sys.exit(autopueba())
    if len(sys.argv) > 1 and sys.argv[1] == "--cerrar-corrida":
        # B3 — también el cierre devuelve error estructurado, nunca traceback.
        resto = sys.argv[2:]
        corrida = resto[0] if resto else None
        tokens, medir, mal = None, [], corrida is None
        i = 1
        while not mal and i < len(resto):
            if resto[i] == "--medir" and i + 1 < len(resto):
                medir.append(resto[i + 1]); i += 2
            elif resto[i] == "--tokens-reales" and i + 1 < len(resto):
                try:
                    tokens = int(resto[i + 1])
                except ValueError:
                    mal = True
                i += 2
            else:
                mal = True
        if mal:
            print(json.dumps({"ruta": "error", "error": "error de petición",
                              "detalle": "uso: --cerrar-corrida ID "
                                         "[--medir ARCHIVO ...] [--tokens-reales N]"},
                             ensure_ascii=False, indent=2))
            sys.exit(3)
        res = cerrar_corrida(corrida, tokens, medir or None)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        sys.exit(3 if res.get("ruta") == "error" else 0)
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    try:
        crudo = (sys.stdin.read() if sys.argv[1] == "-"
                 else Path(sys.argv[1]).read_text(encoding="utf-8"))
        pet = json.loads(crudo)
    except (OSError, json.JSONDecodeError) as e:
        # B3 — error propio en JSON («error de petición»), jamás traceback.
        print(json.dumps({"ruta": "error", "error": "error de petición",
                          "detalle": f"la entrada no se pudo leer como JSON: {e}"},
                         ensure_ascii=False, indent=2))
        sys.exit(3)
    resultado = enrutar(pet)
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    sys.exit(3 if resultado.get("ruta") == "error" else 0)
