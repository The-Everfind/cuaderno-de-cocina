#!/usr/bin/env python3
"""gate.py — Mitad DETERMINISTA del gate del board (sistema-board-v1.md §2).

Verifica un archivo de texto, sin LLM (0 tok):
  a) Ausencia de patrones sensibles (PATRONES, abajo en este script):
     emails, teléfonos, claves de API (sk-…, AKIA…, ghp_…), direcciones
     postales de EE. UU. y credenciales en claro.
  b) Tamaño: estimación de tokens (chars/4) contra --tope (p. ej. 3000).
  c) Con --requiere-fuentes: presencia de al menos una cita/fuente
     (URL http(s) o línea «Fuente:»/«Fuentes:»).

Salida: «OK» o la lista de rechazos. Exit code 0 = OK, 1 = rechazado.
Sin dependencias externas. Uso: python3 gate.py --help
"""
import argparse
import re
import sys

# --- Lista de patrones sensibles (editar aquí) ---------------------------
PATRONES = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("telefono", re.compile(
        r"(?:\+?1[\s.\-]?)?(?:\(\d{3}\)|\d{3})[\s.\-]\d{3}[\s.\-]\d{4}")),
    ("clave-api-sk", re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}\b")),
    ("clave-aws", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("clave-github", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("bearer", re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._\-]{16,}")),
    ("credencial-en-claro", re.compile(
        r"(?i)\b(password|contraseña|api[_ ]?key|secret|token)\s*[:=]\s*\S{6,}")),
    ("direccion-postal", re.compile(
        r"\b\d{1,6}\s+(?:[A-Z][a-z]+\s+){1,3}"
        r"(?:St|Street|Ave|Avenue|Blvd|Boulevard|Rd|Road|Dr|Drive|Ln|Lane|"
        r"Ct|Court|Way|Cir|Circle)\b")),
    ("ssn", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
]

PATRON_FUENTE = re.compile(
    r"(?im)https?://\S+|^\s*fuentes?\s*[:\-]")


def revisar(texto, tope, requiere_fuentes):
    rechazos = []
    for nombre, patron in PATRONES:
        for m in patron.finditer(texto):
            linea = texto.count("\n", 0, m.start()) + 1
            rechazos.append("sensible[%s] línea %d: «%s»"
                            % (nombre, linea, m.group(0)[:40]))
    if tope is not None:
        est = round(len(texto) / 4)
        if est > tope:
            rechazos.append("tokens estimados ≈%d > tope %d" % (est, tope))
    if requiere_fuentes and not PATRON_FUENTE.search(texto):
        rechazos.append("sin fuentes: no hay URL ni línea «Fuente:»")
    return rechazos


def main():
    p = argparse.ArgumentParser(
        description="Gate determinista: patrones sensibles, tope de tok, fuentes.")
    p.add_argument("archivo", help="archivo de texto a verificar")
    p.add_argument("--tope", type=int, default=None,
                   help="tope de tokens estimados (chars/4)")
    p.add_argument("--requiere-fuentes", action="store_true",
                   help="exige al menos una URL o línea «Fuente:»")
    args = p.parse_args()

    try:
        with open(args.archivo, encoding="utf-8") as fh:
            texto = fh.read()
    except OSError as e:
        print("error: no se pudo leer %s (%s)" % (args.archivo, e),
              file=sys.stderr)
        return 1

    rechazos = revisar(texto, args.tope, args.requiere_fuentes)
    if not rechazos:
        print("OK")
        return 0
    print("RECHAZADO (%d):" % len(rechazos))
    for r in rechazos:
        print(" - %s" % r)
    return 1


if __name__ == "__main__":
    sys.exit(main())
