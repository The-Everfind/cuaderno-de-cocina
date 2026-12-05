#!/usr/bin/env python3
"""Board interno (6·3·2) — compuerta y registro de corridas.

Triple destilación: 6 agentes auditan el encargo, 3 juzgan la respuesta,
2 auditan la revisión y emiten. Este script valida el manifiesto, exige
sustancia y acta de cruce por destilación, contrasta los veredictos al
emitir y persiste el resultado. Comandos:
  validar <m.json> · registrar <m.json> --capa N --producto P --cruce X --veredicto V
  latido <m.json> · emitir <m.json> · estado <m.json> · ejemplo <salida.json>
"""
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path

CAPAS = {1: ("encargo", 6, {"ENCARGO_AUDITADO", "ENCARGO_DEVUELTO"}),
         2: ("respuesta", 3, {"CUMPLE", "CUMPLE_CON_CAMBIOS", "NO_CUMPLE"}),
         3: ("revision", 2, {"APROBADO", "APROBADO_CON_CAMBIOS", "RECHAZADO"})}
CAMPOS = ["encargo", "criterios", "productor", "asientos",
          "arbitro_vigilante", "destino_resultado"]
MIN_TEXTO = 200


def cargar(r):
    return json.loads(Path(r).read_text(encoding="utf-8"))


def guardar(r, d):
    r = Path(r)
    tmp = r.with_suffix(r.suffix + ".tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, r)  # atómica: una interrupción no corrompe el manifiesto


def ahora():
    return datetime.now(timezone.utc).isoformat()


def validar(m):
    e = [f"falta el campo obligatorio: {c}" for c in CAMPOS if not m.get(c)]
    if not isinstance(m.get("criterios"), list) or not m["criterios"]:
        e.append("criterios debe ser una lista con al menos 1 criterio medible")
    asientos = m.get("asientos") or {}
    for n, (nombre, cantidad, _) in CAPAS.items():
        lista = asientos.get(f"capa{n}") or []
        if len(lista) != cantidad:
            e.append(f"capa {n} ({nombre}) exige {cantidad} agentes; trae {len(lista)}")
        elif any(not a.get("nombre") or not a.get("ruta") for a in lista):
            e.append(f"capa {n}: cada asiento declara nombre y ruta")
    for n, reg in (m.get("capas") or {}).items():
        n = int(n)
        if reg.get("veredicto") not in CAPAS[n][2]:
            e.append(f"capa {n}: veredicto no válido: {reg.get('veredicto')}")
        for clave in ("producto", "cruce"):
            ruta = reg.get(clave, "")
            if not ruta:
                e.append(f"capa {n}: falta el {clave} registrado")
            elif not Path(ruta).exists():
                e.append(f"capa {n}: el {clave} registrado no existe: {ruta}")
    return e


def cmd_validar(r):
    m = cargar(r)
    errores = validar(m)
    if errores:
        print("MANIFIESTO INVÁLIDO:")
        [print(f" - {x}") for x in errores]
        return 1
    print("MANIFIESTO VÁLIDO")
    for n, (nombre, cantidad, _) in CAPAS.items():
        nombres = ", ".join(a["nombre"] for a in m["asientos"][f"capa{n}"])
        print(f"Capa {n} — {nombre} ({cantidad} agentes): {nombres}")
    print(f"Productor (no vota): {m['productor']}\n"
          f"Árbitro vigilante: {m['arbitro_vigilante']}\n"
          f"Destino del resultado: {m['destino_resultado']}\n"
          f"Criterios medibles: {len(m['criterios'])}")
    return 0


def cmd_registrar(r, capa, producto, cruce, veredicto):
    m = cargar(r)
    if veredicto not in CAPAS[capa][2]:
        print(f"veredicto no válido para la capa {capa}: {veredicto} "
              f"(válidos: {sorted(CAPAS[capa][2])})")
        return 1
    for ruta, que in ((producto, "el producto"), (cruce, "el acta del cruce")):
        if not Path(ruta).exists():
            print(f"{que} no existe: {ruta}")
            return 1
    tp = Path(producto).read_text(encoding="utf-8", errors="replace")
    tc = Path(cruce).read_text(encoding="utf-8", errors="replace")
    if len(tp.strip()) < MIN_TEXTO or len(tc.strip()) < MIN_TEXTO:
        print(f"sustancia mínima no alcanzada ({MIN_TEXTO} caracteres útiles "
              f"en producto y acta); vacío o relleno no registra")
        return 1
    asientos = (m.get("asientos") or {}).get(f"capa{capa}") or []
    ausentes = [a["nombre"] for a in asientos if a["nombre"] not in tc]
    if ausentes:
        print(f"el acta del cruce no nombra a estos asientos: {', '.join(ausentes)}")
        return 1
    if capa > 1 and str(capa - 1) not in (m.get("capas") or {}):
        print(f"la capa {capa - 1} aún no está registrada; van en serie")
        return 1
    ts = ahora()
    m.setdefault("capas", {})[str(capa)] = {
        "producto": producto, "cruce": cruce, "veredicto": veredicto,
        "registrado_en": ts}
    m["ultimo_latido"] = ts
    guardar(r, m)
    print(f"capa {capa} registrada: {veredicto}")
    return 0


def cmd_emitir(r):
    m = cargar(r)
    errores = validar(m)
    if errores:
        print("NO SE EMITE: manifiesto inválido")
        [print(f" - {x}") for x in errores]
        return 1
    capas = m.get("capas") or {}
    faltan = [c for c in ("1", "2", "3") if c not in capas]
    if faltan:
        print(f"NO SE EMITE: faltan las capas {', '.join(faltan)}")
        return 1
    if capas["1"]["veredicto"] == "ENCARGO_DEVUELTO":
        print("NO SE EMITE: la capa 1 devolvió el encargo; la corrida se detiene")
        return 1
    resultado = capas["3"]["veredicto"]
    if (capas["2"]["veredicto"] == "NO_CUMPLE" and resultado == "APROBADO"
            and not (m.get("justificacion_capa3") or "").strip()):
        print("NO SE EMITE: capa 2 en NO_CUMPLE y capa 3 APROBADO sin "
              "justificación registrada (campo justificacion_capa3)")
        return 1
    print(f"RESULTADO FINAL — BOARD INTERNO\n"
          f"Capa 1 (6, encargo): {capas['1']['veredicto']}\n"
          f"Capa 2 (3, respuesta): {capas['2']['veredicto']}\n"
          f"Capa 3 (2, revisión): {resultado}\nRESULTADO: {resultado}")
    destino = Path(r).parent / "resultado-final.md"
    destino.write_text(
        f"# Resultado final — Board Interno\n\n**RESULTADO: {resultado}**\n\n"
        f"- Capa 1: {capas['1']['veredicto']}\n- Capa 2: {capas['2']['veredicto']}\n"
        f"- Capa 3: {resultado}\n", encoding="utf-8")
    print(f"Resultado persistido en: {destino}")
    return 0


def cmd_ejemplo(r):
    def s(n, base):
        return [{"nombre": f"{base}{i}", "ruta": "ruta-gratuita"}
                for i in range(1, n + 1)]
    guardar(r, {
        "encargo": "Encargo de ejemplo para probar la compuerta.",
        "criterios": ["criterio medible 1", "criterio medible 2"],
        "productor": "productor-de-ejemplo (no vota)",
        "asientos": {"capa1": s(6, "agente-"), "capa2": s(3, "revisor-"),
                     "capa3": s(2, "meta-")},
        "arbitro_vigilante": "arbitro-de-ejemplo",
        "destino_resultado": "chat del encargo",
        "ventanas_min": {"1": 60, "2": 45, "3": 30, "latido": 15},
        "creado_en": ahora(), "capas": {}})
    print(f"manifiesto de ejemplo escrito en {r}")
    return 0


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    comando, ruta = argv[1], argv[2]
    if comando == "validar":
        return cmd_validar(ruta)
    if comando == "ejemplo":
        return cmd_ejemplo(ruta)
    if comando == "estado":
        capas = cargar(ruta).get("capas") or {}
        for c in ("1", "2", "3"):
            reg = capas.get(c)
            print(f"capa {c}: {'registrada — ' + reg['veredicto'] if reg else 'pendiente'}")
        return 0
    if comando == "latido":
        m = cargar(ruta)
        m["ultimo_latido"] = ahora()
        guardar(ruta, m)
        print(f"latido actualizado: {m['ultimo_latido']}")
        return 0
    if comando == "emitir":
        return cmd_emitir(ruta)
    if comando == "registrar":
        opts = dict(zip(argv[3::2], argv[4::2]))
        faltan = [k for k in ("--capa", "--producto", "--cruce", "--veredicto")
                  if k not in opts]
        if faltan:
            print(f"faltan argumentos: {', '.join(faltan)} (--cruce es obligatorio: "
                  f"cada destilación es agente vs agente)")
            return 1
        return cmd_registrar(ruta, int(opts["--capa"]), opts["--producto"],
                             opts["--cruce"], opts["--veredicto"])
    print(f"comando desconocido: {comando}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
