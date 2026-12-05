#!/usr/bin/env python3
"""Implementación ÚNICA de la compuerta de paquetes para scripts (L-16,
Board Interno 2026-12-04): valida un archivo de paquete con
validar_paquete.py y devuelve la lista de errores nombrados (vacía =
paquete válido, despacho autorizado). Falla cerrada: sin compuerta
localizable no hay despacho.

La importan, sin reimplementarla: board-arquitectura/programas/distribuir.py
y enjambre-de-agentes/enjambre.py (antes duplicada en ambos, F-16).
"""
import os

RUTA_VALIDADOR_DEFECTO = os.path.expanduser(
    os.environ.get("VALIDAR_PAQUETE_PY",
                   "~/workspace/contexto-completo-prompts/validar_paquete.py"))


def errores_de_paquete(ruta_archivo, proveedor, ruta_validador=None):
    import importlib.util
    ruta_validador = ruta_validador or RUTA_VALIDADOR_DEFECTO
    if not os.path.isfile(ruta_validador):
        return [f"no se encontró la compuerta validar_paquete.py en "
                f"{ruta_validador} — sin compuerta no hay despacho"]
    spec = importlib.util.spec_from_file_location("validar_paquete",
                                                  ruta_validador)
    vp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vp)
    if proveedor not in vp.TOPES:
        return [f"proveedor «{proveedor}» desconocido para la compuerta "
                f"(válidos: {', '.join(sorted(vp.TOPES))})"]
    try:
        with open(ruta_archivo, encoding="utf-8") as f:
            texto = f.read()
    except OSError as e:
        return [f"no se pudo leer el paquete «{ruta_archivo}»: {e}"]
    vp.errores = []
    vp.avisos = []
    vp.validar_paquete(texto, proveedor)
    return list(vp.errores)
