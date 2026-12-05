#!/usr/bin/env python3
"""Rearma el paquete de Grok en la menor cantidad de bloques al tope de arranque.

Orden de Sergio (2026-12-02 10:15 PT): bloques máximos aceptados por el cuadro
de mensaje de Grok. Tope de arranque = 35.419 B (la parte mayor que ya pasó en
el panel). Las piezas van enteras y en orden; solo la pieza 10 (35.419 B) ocupa
un bloque sola, sin encabezado de bloque (no cabe ni un byte más): su aviso va
al final del bloque anterior.
"""
import os

BASE = os.path.expanduser("~/workspace/board-arquitectura/distribucion/grok")
SALIDA = os.path.join(BASE, "bloques")
TOPE = 35419

ORDEN = (
    [f"pieza-{i:02d}-de-20.md" for i in range(1, 10)]
    + ["pieza-10a-de-20.md", "pieza-10b-de-20.md", "pieza-10c-de-20.md"]
    + [f"pieza-{i:02d}-de-20.md" for i in range(11, 21)]
    + ["delta-01.md", "delta-02.md", "delta-03.md"]
)

NOMBRE = {f"pieza-{i:02d}-de-20.md": f"pieza {i} de 20" for i in range(1, 21)}
NOMBRE.update(
    {
        "pieza-10a-de-20.md": "pieza 10 de 20 (parte A de 3)",
        "pieza-10b-de-20.md": "pieza 10 de 20 (parte B de 3)",
        "pieza-10c-de-20.md": "pieza 10 de 20 (parte C de 3)",
    }
)
NOMBRE.update(
    {"delta-01.md": "delta 1 de 3", "delta-02.md": "delta 2 de 3", "delta-03.md": "delta 3 de 3"}
)

contenidos = {}
for nombre in ORDEN:
    with open(os.path.join(BASE, nombre), encoding="utf-8") as f:
        contenidos[nombre] = f.read()

SEP = "\n\n---\n\n"


def encabezado(n_bloque, total_bloques, piezas):
    lista = ", ".join(NOMBRE[p] for p in piezas)
    return (
        f"BLOQUE {n_bloque} DE {total_bloques} — ENTREGA A GROK (alta del board). "
        f"Este bloque contiene, en orden: {lista}. "
        "Acusa recibo de CADA pieza con su fórmula exacta (la que trae su propio encabezado ENTREGA). "
        "El paquete completo forma una sola optimización: no ejecutes nada hasta recibir el último bloque."
    )


# Empaque voraz en orden, reservando el encabezado del bloque.
bloques = []
actual = []
for nombre in ORDEN:
    candidato = actual + [nombre]
    texto = SEP.join(contenidos[p] for p in candidato)
    if len(texto.encode("utf-8")) + 700 <= TOPE:
        actual = candidato
    else:
        bloques.append(actual)
        actual = [nombre]
if actual:
    bloques.append(actual)

os.makedirs(SALIDA, exist_ok=True)
total = len(bloques)
for i, piezas in enumerate(bloques, 1):
    cuerpo = SEP.join(contenidos[p] for p in piezas)
    texto = encabezado(i, total, piezas) + "\n\n" + cuerpo
    ruta = os.path.join(SALIDA, f"bloque-{i:02d}-de-{total:02d}.md")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)
    print(f"{ruta}  {len(texto.encode('utf-8'))} B  ->  {', '.join(NOMBRE[p] for p in piezas)}")
print(f"Total: {total} bloques")
