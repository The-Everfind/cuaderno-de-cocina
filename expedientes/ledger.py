#!/usr/bin/env python3
"""ledger.py — Registro en disco de corridas del sistema del board (v1).

Cada corrida se anota como una línea JSON en
~/workspace/board-arquitectura/hidden_files/ledger/corridas.jsonl

Subcomandos:
  add    Anota una corrida.
  stats  Calcula las 3 métricas del sistema (sistema-board-v1.md §5):
         adherencia a la matriz, relevos sin usuario y corridas dentro
         de presupuesto (topes del §4).

Sin dependencias externas. Uso: python3 ledger.py --help
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

BASE = os.path.expanduser("~/workspace/board-arquitectura")
LEDGER_PATH = os.path.join(BASE, "hidden_files", "ledger", "corridas.jsonl")

# Topes provisionales por corrida (sistema-board-v1.md §4). None = sin tope
# de tok de IA (0 tok LLM / 0 tok IA): cualquier consumo > 0 lo viola.
TOPES = {
    "research": 6000,
    "auditoria": 5000,
    "arbitraje": 3000,
    "vision": 1500,
    "extraccion": 0,
    "redaccion": 3000,
    "codigo": 6000,
    "debate": 12000,
    "skills": 1500,
    "publicacion": 0,
    "deterministas": 0,
}

SI_NO = ("si", "no")


def cmd_add(args):
    rec = {
        "ts": args.ts or datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tarea": args.tarea,
        "primaria": args.primaria,
        "ruta_usada": args.ruta_usada,
        "ruta_matriz": args.ruta_matriz,
        "tok_in": args.tok_in,
        "tok_out": args.tok_out,
        "tok_tipo": args.tok_tipo,
        "relevo": args.relevo,
        "motivo_relevo": args.motivo_relevo or "",
        "relevo_sin_usuario": args.relevo_sin_usuario or "",
        "veredicto": args.veredicto or "",
        "estado": args.estado,
        "prueba": bool(args.prueba),
    }
    os.makedirs(os.path.dirname(LEDGER_PATH), exist_ok=True)
    with open(LEDGER_PATH, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("anotada: %s | %s | estado=%s%s" % (
        rec["ts"], rec["tarea"], rec["estado"],
        " | PRUEBA" if rec["prueba"] else ""))
    return 0


def _pct(num, den):
    return (100.0 * num / den) if den else None


def _fmt(pct, n, den):
    if pct is None:
        return "sin datos (0 corridas aplicables)"
    return "%.1f%% (%d/%d)" % (pct, n, den)


def cmd_stats(args):
    if not os.path.exists(LEDGER_PATH):
        print("sin datos: el ledger no existe (%s)" % LEDGER_PATH)
        return 0
    recs = []
    with open(LEDGER_PATH, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                try:
                    recs.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    if not args.incluir_pruebas:
        recs = [r for r in recs if not r.get("prueba")]
    if not recs:
        print("sin datos: no hay corridas registradas")
        return 0

    n = len(recs)

    # 1. Adherencia a la matriz
    adh_ok = sum(1 for r in recs if r.get("ruta_usada") == r.get("ruta_matriz"))

    # 2. Relevos sin usuario: sobre las corridas que tuvieron relevo
    con_relevo = [r for r in recs if r.get("relevo") == "si"]
    rel_ok = sum(1 for r in con_relevo if r.get("relevo_sin_usuario") == "si")

    # 3. Dentro de presupuesto: solo corridas con tarea conocida y tok dados
    medibles, dentro, fuera_detalle = 0, 0, []
    for r in recs:
        tope = TOPES.get((r.get("tarea") or "").lower())
        if tope is None or r.get("tok_in") is None or r.get("tok_out") is None:
            continue
        medibles += 1
        total = (r.get("tok_in") or 0) + (r.get("tok_out") or 0)
        if total <= tope:
            dentro += 1
        else:
            fuera_detalle.append("%s: %d > %d" % (r.get("tarea"), total, tope))

    print("Corridas consideradas: %d%s" % (
        n, "" if args.incluir_pruebas else " (pruebas excluidas)"))
    print("1. Adherencia a la matriz: %s (meta >=90%%)"
          % _fmt(_pct(adh_ok, n), adh_ok, n))
    print("2. Relevos sin usuario: %s (meta >=95%%)"
          % _fmt(_pct(rel_ok, len(con_relevo)), rel_ok, len(con_relevo)))
    print("3. Dentro de presupuesto: %s (meta >=90%% de las medidas)"
          % _fmt(_pct(dentro, medibles), dentro, medibles))
    for d in fuera_detalle:
        print("   fuera de tope -> %s" % d)
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        description="Ledger de corridas del sistema del board (JSONL en disco).")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="Anota una corrida.")
    a.add_argument("--tarea", required=True,
                   help="research|auditoria|arbitraje|vision|extraccion|"
                        "redaccion|codigo|debate|skills|publicacion|deterministas")
    a.add_argument("--primaria", required=True, help="IA/ruta primaria usada")
    a.add_argument("--ruta-usada", required=True)
    a.add_argument("--ruta-matriz", required=True,
                   help="ruta que manda la matriz para esa tarea")
    a.add_argument("--tok-in", type=int, default=None)
    a.add_argument("--tok-out", type=int, default=None)
    a.add_argument("--tok-tipo", choices=["exacto", "estimado"], default="estimado")
    a.add_argument("--relevo", choices=list(SI_NO), default="no")
    a.add_argument("--motivo-relevo", default="")
    a.add_argument("--relevo-sin-usuario", choices=list(SI_NO), default="",
                   help="si hubo relevo: ¿se resolvió sin Sergio? si|no")
    a.add_argument("--veredicto", default="")
    a.add_argument("--estado", choices=["ok", "fallo", "cb"], default="ok")
    a.add_argument("--ts", default="", help="ISO 8601; por defecto, ahora (UTC)")
    a.add_argument("--prueba", action="store_true",
                   help="marca la corrida como prueba de humo (stats la excluye)")
    a.set_defaults(fn=cmd_add)

    s = sub.add_parser("stats", help="Calcula las 3 métricas del sistema.")
    s.add_argument("--incluir-pruebas", action="store_true",
                   help="incluye las corridas marcadas como prueba")
    s.set_defaults(fn=cmd_stats)
    return p


if __name__ == "__main__":
    args = build_parser().parse_args()
    sys.exit(args.fn(args))
