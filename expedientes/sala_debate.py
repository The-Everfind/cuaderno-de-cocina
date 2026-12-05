#!/usr/bin/env python3
"""Sala de debate del board — núcleo determinista (mecanismo convergente M3).

Expediente canónico único por tema (archivo .md en disco). Este script NO llama
a ninguna API ni a ningún LLM: abre el expediente, valida el formato fundido
del board, anexa las intervenciones CRUDAS (sin reescribir ni resumir),
imprime el consolidado para pegar por ronda y cierra con el ACTA y la tabla
de votos leída del propio expediente. Costo de transporte para Jarvis: 0 tok.

Formato de intervención (una línea de cabecera + el texto crudo):
    I<id>|R<ronda>|<IA>|<ACTO>|ref:<códigos o ->|v:<voto o ->|conf:<0-100 o ->
    <punto 1> | <punto 2> | ...        (máx 5 puntos, ≤15 palabras c/u, ≤120 total)

Metadata mínima del expediente (6 campos): tema · estado · turnos_max ·
turno_actual · participantes · convergencia.
"""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

ACTOS = {"PROPONE", "APOYA", "REFUTA", "AJUSTA", "FALTANTE", "VOTO"}
VOTOS = {"ADOPT", "REJECT", "COND", "PASS", "FAIL", "REVIEW", "NONE", "NEW", "-"}
MAX_PUNTOS = 5
MAX_PALABRAS_PUNTO = 15
MAX_PALABRAS_TOTAL = 120
FRENO_BYTES = 24 * 1024  # 24 KB: freno duro del expediente

META_CAMPOS = ("tema", "estado", "turnos_max", "turno_actual", "participantes", "convergencia")
RE_META = re.compile(r"^(tema|estado|turnos_max|turno_actual|participantes|convergencia):\s*(.*)$")
RE_INTERVENCION = re.compile(
    r"^I(\d+)\|R(\d+)\|([^|]+)\|([^|]+)\|ref:([^|]*)\|v:([^|]*)\|conf:([^|]*)\s*$"
)


def morir(motivo: str) -> "SystemExit":
    print(f"RECHAZADO: {motivo}", file=sys.stderr)
    raise SystemExit(1)


def slugify(texto: str) -> str:
    nfkd = unicodedata.normalize("NFKD", texto)
    ascii_txt = "".join(c for c in nfkd if not unicodedata.combining(c))
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_txt.lower()).strip("-")
    return slug or "sin-tema"


def leer_expediente(ruta: Path) -> tuple[list[str], dict[str, str]]:
    if not ruta.exists():
        morir(f"no existe el expediente: {ruta}")
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    for ln in lineas:
        m = RE_META.match(ln)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    faltantes = [c for c in META_CAMPOS if c not in meta]
    if faltantes:
        morir(f"expediente sin metadata mínima; faltan: {', '.join(faltantes)}")
    return lineas, meta


def guardar_meta(ruta: Path, lineas: list[str], cambios: dict[str, str]) -> None:
    nuevas = []
    for ln in lineas:
        m = RE_META.match(ln)
        if m and m.group(1) in cambios:
            nuevas.append(f"{m.group(1)}: {cambios[m.group(1)]}")
        else:
            nuevas.append(ln)
    ruta.write_text("\n".join(nuevas) + "\n", encoding="utf-8")


def intervenciones(lineas: list[str]) -> list[re.Match]:
    return [m for ln in lineas if (m := RE_INTERVENCION.match(ln))]


# ---------------------------------------------------------------- abrir
def cmd_abrir(args: argparse.Namespace) -> None:
    directorio = Path(args.dir)
    directorio.mkdir(parents=True, exist_ok=True)
    participantes = ",".join(p.strip() for p in args.participantes.split(",") if p.strip())
    if not participantes:
        morir("la lista de participantes quedó vacía")
    if args.turnos_max < 1:
        morir("turnos-max debe ser ≥ 1")
    ruta = directorio / f"debate-{slugify(args.tema)}.md"
    if ruta.exists():
        morir(f"ya existe el expediente: {ruta}")
    contenido = (
        f"# Debate: {args.tema}\n"
        f"tema: {args.tema}\n"
        "estado: abierto\n"
        f"turnos_max: {args.turnos_max}\n"
        "turno_actual: 0\n"
        f"participantes: {participantes}\n"
        "convergencia: no\n"
        "\n"
        "## Intervenciones\n"
    )
    ruta.write_text(contenido, encoding="utf-8")
    print(f"EXPEDIENTE CREADO: {ruta} ({ruta.stat().st_size} bytes)")


# ---------------------------------------------------------------- anexar
def cmd_anexar(args: argparse.Namespace) -> None:
    ruta = Path(args.archivo)
    # FRENO: expediente por encima de 24 KB no acepta más anexos.
    if ruta.exists() and ruta.stat().st_size > FRENO_BYTES:
        morir(f"freno de tamaño: el expediente supera 24 KB ({ruta.stat().st_size} bytes)")
    lineas, meta = leer_expediente(ruta)
    if meta["estado"] != "abierto":
        morir(f"el debate no está abierto (estado: {meta['estado']})")

    acto = args.acto.upper()
    if acto not in ACTOS:
        morir(f"acto fuera del conjunto {sorted(ACTOS)}: {args.acto}")
    voto = args.voto.upper()
    if voto not in VOTOS:
        morir(f"voto fuera del conjunto {sorted(VOTOS)}: {args.voto}")
    conf = args.conf.strip()
    if conf != "-":
        if not conf.isdigit() or not (0 <= int(conf) <= 100):
            morir(f"conf debe ser '-' o un entero 0-100: {args.conf}")

    puntos = [p.strip() for p in args.texto.split("|")]
    if any(not p for p in puntos):
        morir("hay un punto vacío en el texto (separador '|' sin contenido)")
    if len(puntos) > MAX_PUNTOS:
        morir(f"máximo {MAX_PUNTOS} puntos por intervención; llegaron {len(puntos)}")
    for i, p in enumerate(puntos, 1):
        n = len(p.split())
        if n > MAX_PALABRAS_PUNTO:
            morir(f"el punto {i} tiene {n} palabras; máximo {MAX_PALABRAS_PUNTO} por punto")
    total = sum(len(p.split()) for p in puntos)
    if total > MAX_PALABRAS_TOTAL:
        morir(f"el texto tiene {total} palabras; máximo {MAX_PALABRAS_TOTAL} por intervención")

    turno_actual = int(meta["turno_actual"])
    turnos_max = int(meta["turnos_max"])
    if turno_actual >= turnos_max:
        morir(f"tope de turnos alcanzado ({turno_actual}/{turnos_max}); cerrar con acta")

    previas = intervenciones(lineas)
    nuevo_id = len(previas) + 1
    n_part = len([p for p in meta["participantes"].split(",") if p.strip()])
    ronda = args.ronda if args.ronda is not None else (turno_actual // max(n_part, 1)) + 1

    cabecera = (
        f"I{nuevo_id}|R{ronda}|{args.ia}|{acto}|ref:{args.ref.strip()}|v:{voto}|conf:{conf}"
    )
    bloque = f"\n{cabecera}\n{args.texto.strip()}\n"
    with ruta.open("a", encoding="utf-8") as f:
        f.write(bloque)
    # Releer y actualizar turno_actual en la metadata.
    lineas2, _ = leer_expediente(ruta)
    guardar_meta(ruta, lineas2, {"turno_actual": str(turno_actual + 1)})
    print(f"ANEXADO {cabecera} (expediente: {ruta.stat().st_size} bytes)")


# ---------------------------------------------------------------- estado
def cmd_estado(args: argparse.Namespace) -> None:
    ruta = Path(args.archivo)
    if not ruta.exists():
        morir(f"no existe el expediente: {ruta}")
    sys.stdout.write(ruta.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- acta
def cmd_acta(args: argparse.Namespace) -> None:
    ruta = Path(args.archivo)
    lineas, meta = leer_expediente(ruta)
    if meta["estado"] != "abierto":
        morir(f"el debate ya está cerrado (estado: {meta['estado']})")
    # Último voto real (distinto de '-') por IA, leído del propio expediente.
    ultimos: dict[str, str] = {}
    orden: list[str] = []
    for m in intervenciones(lineas):
        ia, voto = m.group(3), m.group(6)
        if ia not in orden:
            orden.append(ia)
        if voto != "-":
            ultimos[ia] = voto
    for p in (x.strip() for x in meta["participantes"].split(",")):
        if p and p not in orden:
            orden.append(p)
    filas = "\n".join(f"| {ia} | {ultimos.get(ia, 'sin voto')} |" for ia in orden)
    acta = (
        "\n## ACTA\n"
        f"convergencia: {args.convergencia}\n"
        f"intervenciones: {len(intervenciones(lineas))}\n"
        "\n"
        "| IA | Último voto |\n"
        "|---|---|\n"
        f"{filas}\n"
    )
    with ruta.open("a", encoding="utf-8") as f:
        f.write(acta)
    lineas2, _ = leer_expediente(ruta)
    guardar_meta(ruta, lineas2, {"estado": "cerrado", "convergencia": args.convergencia})
    print(f"ACTA ANEXADA: debate cerrado (convergencia: {args.convergencia})")
    print("| IA | Último voto |")
    print("|---|---|")
    print(filas)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="sala_debate.py",
        description="Sala de debate del board (M3): expediente canónico único, "
        "anexos crudos validados, consolidado y acta. Sin llamadas a APIs.",
    )
    sub = parser.add_subparsers(dest="comando", required=True)

    p = sub.add_parser("abrir", help="crea el expediente canónico de un tema")
    p.add_argument("--tema", required=True)
    p.add_argument("--participantes", required=True, help="lista separada por comas")
    p.add_argument("--turnos-max", type=int, default=12)
    p.add_argument("--dir", required=True, help="carpeta donde crear el expediente")
    p.set_defaults(fn=cmd_abrir)

    p = sub.add_parser("anexar", help="valida y anexa una intervención cruda")
    p.add_argument("--archivo", required=True)
    p.add_argument("--ia", required=True)
    p.add_argument("--acto", required=True, help="|".join(sorted(ACTOS)))
    p.add_argument("--ref", default="-")
    p.add_argument("--voto", default="-", help="|".join(sorted(VOTOS)))
    p.add_argument("--conf", default="-")
    p.add_argument("--ronda", type=int, default=None, help="si se omite, se calcula del turno")
    p.add_argument("--texto", required=True, help="puntos separados por ' | '")
    p.set_defaults(fn=cmd_anexar)

    p = sub.add_parser("estado", help="imprime el expediente íntegro (consolidado)")
    p.add_argument("--archivo", required=True)
    p.set_defaults(fn=cmd_estado)

    p = sub.add_parser("acta", help="cierra el debate y anexa el ACTA con la tabla de votos")
    p.add_argument("--archivo", required=True)
    p.add_argument("--convergencia", choices=["si", "no"], required=True)
    p.set_defaults(fn=cmd_acta)

    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
