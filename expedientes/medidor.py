#!/usr/bin/env python3
"""medidor.py — Medidor de tokens del sistema del board (v1).

Dos modos:
  - Estimación por caracteres (chars/4, APROXIMADA, declarada como tal):
      python3 medidor.py --texto "..." | --archivo ruta | (stdin)
  - Uso exacto desde un JSON de respuesta de API con campo "usage"
    (prompt_tokens/input_tokens + completion_tokens/output_tokens,
    o un total_tokens directo):
      python3 medidor.py --usage respuesta.json

Salida: exactamente 1 línea:  tok≈N (estimado)  |  tok=N (exacto)
Sin dependencias externas.
"""
import argparse
import json
import sys


def estimar(texto):
    return round(len(texto) / 4)


def desde_usage(data):
    usage = data.get("usage", data)
    if not isinstance(usage, dict):
        return None
    if isinstance(usage.get("total_tokens"), int):
        return usage["total_tokens"]
    total = 0
    vistos = False
    for clave in ("prompt_tokens", "input_tokens",
                  "completion_tokens", "output_tokens"):
        val = usage.get(clave)
        if isinstance(val, int):
            total += val
            vistos = True
    return total if vistos else None


def main():
    p = argparse.ArgumentParser(
        description="Estima tokens (chars/4) o suma el usage exacto de una API.")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--texto", help="texto literal a estimar")
    g.add_argument("--archivo", help="archivo de texto a estimar")
    g.add_argument("--usage", help="JSON de respuesta de API con campo usage")
    args = p.parse_args()

    if args.usage:
        with open(args.usage, encoding="utf-8") as fh:
            total = desde_usage(json.load(fh))
        if total is None:
            print("error: el JSON no trae usage reconocible", file=sys.stderr)
            return 1
        print("tok=%d (exacto)" % total)
        return 0

    if args.texto is not None:
        texto = args.texto
    elif args.archivo:
        with open(args.archivo, encoding="utf-8") as fh:
            texto = fh.read()
    else:
        texto = sys.stdin.read()
    print("tok≈%d (estimado)" % estimar(texto))
    return 0


if __name__ == "__main__":
    sys.exit(main())
