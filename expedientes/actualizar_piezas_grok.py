#!/usr/bin/env python3
"""Actualiza las piezas vencidas del paquete de Grok con las versiones vigentes.

Orden de Sergio (2026-12-02 10:18 PT): «revisa que tenga los skills
actualizados para que no hagas doble trabajo». Comparación ejecutada el mismo
día: piezas 8, 10 y 17 diferían de la vigente; el resto, idénticas.
- Pieza 8  -> provider_quota_contingency_ladder vigente (4 secciones nuevas).
- Pieza 10 -> gestor_ias_conectores vigente (71.811 B; va en 3 partes A/B/C).
- Pieza 17 -> prompt canónico vigente (cifra de ranking corregida: 4,5–9,2×).
"""
import os

BASE = os.path.expanduser("~/workspace/board-arquitectura/distribucion/grok")
SKILLS = os.path.expanduser("~/workspace/custom-skills")
CANON = os.path.expanduser("~/workspace/mecanismo-aplicacion/prompt-busqueda-virales-v3.md")


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def guardar(nombre, texto):
    with open(os.path.join(BASE, nombre), "w", encoding="utf-8") as f:
        f.write(texto)
    print(nombre, len(texto.encode("utf-8")), "B")


# --- Pieza 8: provider_quota vigente ---
vieja8 = leer(os.path.join(BASE, "pieza-08-de-20.md"))
encab8 = vieja8[: vieja8.find("# Provider")] if "# Provider" in vieja8 else None
skill8 = leer(os.path.join(SKILLS, "provider_quota_contingency_ladder", "SKILL.md"))
if encab8 is None:
    # Reconstruye el encabezado desde el patrón del paquete
    lineas = vieja8.splitlines()
    corte = next(i for i, l in enumerate(lineas) if l.startswith("#"))
    encab8 = "\n".join(lineas[:corte]) + "\n\n"
guardar("pieza-08-de-20.md", encab8 + skill8)

# --- Pieza 17: canónico vigente ---
vieja17 = leer(os.path.join(BASE, "pieza-17-de-20.md"))
corte = vieja17.find("# PROMPT")
encab17 = vieja17[:corte]
canon = leer(CANON)
guardar("pieza-17-de-20.md", encab17 + canon)

# --- Pieza 10: gestor vigente en 3 partes ---
gestor = leer(os.path.join(SKILLS, "gestor_ias_conectores", "SKILL.md"))
TOPE_PARTE = 34400  # deja sitio al encabezado ENTREGA de cada parte
lineas = gestor.splitlines(keepends=True)
partes, actual, tam = [], "", 0
for ln in lineas:
    b = len(ln.encode("utf-8"))
    if tam + b > TOPE_PARTE and actual:
        partes.append(actual)
        actual, tam = "", 0
    actual += ln
    tam += b
if actual:
    partes.append(actual)
assert len(partes) == 3, f"el gestor dio {len(partes)} partes, se esperaban 3"
letras = ["A", "B", "C"]
for letra, cuerpo in zip(letras, partes):
    encab = (
        f"ENTREGA A GROK — Pieza 10 de 20 del paquete de alta del board, parte {letra} de 3 "
        f"(skill gestor_ias_conectores, versión vigente 2026-12-02). Acusa recibo SOLO con: "
        f"«Recibida pieza 10 de 20 — skill gestor_ias_conectores (parte {letra} de 3)». "
        "El paquete completo forma una sola optimización: no ejecutes nada hasta recibir la pieza 20 y el delta.\n\n"
    )
    guardar(f"pieza-10{letra.lower()}-de-20.md", encab + cuerpo)
print("OK — piezas 8, 10 (A/B/C) y 17 actualizadas a la versión vigente")
