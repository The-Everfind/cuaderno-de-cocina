#!/usr/bin/env python3
"""Prueba de proceso de la regla anti-deriva (skill
protocolo_resolucion_contingencia, afinamiento 2026-12-03; ítem 7 de la
lista única firmada por el mini board el 2026-12-03).

Simula ciclos de un frente de verificación sobre estados falsos y
comprueba que el trigger objetivo dispara exactamente cuando debe:

    LISTA_FIRMADA ∧ SIN CONSTRUCTOR VIVO ∧ suite en PASS
    durante 3 ciclos consecutivos -> PROBLEMA_DERIVA (BLOQUEADO_POR_DERIVA)

Casos: (1) deriva real dispara al 3.er ciclo; (2) constructor VIVO en
cualquiera de los ciclos reinicia el contador (una construcción legítima
en curso no dispara); (3) constructor REGISTRADO PERO MUERTO no cuenta
como vivo (liveness, no registro) y la deriva dispara igual; (4) sin
lista firmada no hay deriva aunque el estado se repita; (5) suite en
falla rompe la condición (eso es otro problema, no deriva); (6) el
redespacho con tope de 3 reintentos: agotado el tope, el estado pasa a
EN CONSULTA sin nuevos redespachos automáticos.
"""
import sys

TOPE_CICLOS = 3
TOPE_REINTENTOS = 3


def evaluar(ciclos):
    """ciclos: lista de dicts {lista_firmada, constructor_vivo, suite_pass}.
    Devuelve (dispara_en_ciclo | None, eventos)."""
    racha = 0
    for i, c in enumerate(ciclos, 1):
        if c["lista_firmada"] and not c["constructor_vivo"] and c["suite_pass"]:
            racha += 1
        else:
            racha = 0
        if racha >= TOPE_CICLOS:
            return i, ["PROBLEMA_DERIVA", "BLOQUEADO_POR_DERIVA", "REDESPACHO"]
    return None, []


def redespachos(resultados):
    """resultados: lista de bool (éxito de cada redespacho). Devuelve
    (n_redespachos, estado_final)."""
    n = 0
    for ok in resultados:
        if ok:
            return n + 1, "CONSTRUCTOR_EN_MARCHA"
        n += 1
        if n >= TOPE_REINTENTOS:
            return n, "EN_CONSULTA"
    return n, "CONSTRUCTOR_EN_MARCHA" if resultados and resultados[-1] else "SIN_EJECUTAR"


def ciclo(lista=True, vivo=False, suite=True):
    return {"lista_firmada": lista, "constructor_vivo": vivo, "suite_pass": suite}


def main() -> int:
    fallos = []

    def caso(nombre, obtenido, esperado):
        ok = obtenido == esperado
        print(f"{'PASS' if ok else 'FAIL'}  {nombre}: {obtenido!r}")
        if not ok:
            fallos.append(f"{nombre}: esperado {esperado!r}, obtenido {obtenido!r}")

    # (1) deriva real: dispara exactamente en el ciclo 3
    d, ev = evaluar([ciclo(), ciclo(), ciclo()])
    caso("deriva dispara al 3.er ciclo", d, 3)
    caso("eventos de deriva", ev, ["PROBLEMA_DERIVA", "BLOQUEADO_POR_DERIVA", "REDESPACHO"])
    # antes del 3 no dispara
    d, _ = evaluar([ciclo(), ciclo()])
    caso("sin disparo en 2 ciclos", d, None)
    # (2) constructor vivo reinicia el contador
    d, _ = evaluar([ciclo(), ciclo(), ciclo(vivo=True), ciclo(), ciclo()])
    caso("constructor vivo reinicia", d, None)
    d, _ = evaluar([ciclo(), ciclo(), ciclo(vivo=True), ciclo(), ciclo(), ciclo()])
    caso("tras el vivo, dispara a los 3 nuevos", d, 6)
    # (3) registrado pero muerto = no vivo (el simulador modela vida, no registro)
    d, _ = evaluar([ciclo(vivo=False), ciclo(vivo=False), ciclo(vivo=False)])
    caso("constructor muerto no cuenta como vivo", d, 3)
    # (4) sin lista firmada no hay deriva
    d, _ = evaluar([ciclo(lista=False)] * 5)
    caso("sin lista firmada no dispara", d, None)
    # (5) suite en falla rompe la condición
    d, _ = evaluar([ciclo(), ciclo(), ciclo(suite=False), ciclo(), ciclo()])
    caso("suite en falla rompe la racha", d, None)
    # (6) tope de reintentos
    caso("redespacho con éxito al 2.º", redespachos([False, True]), (2, "CONSTRUCTOR_EN_MARCHA"))
    caso("tope agotado -> EN CONSULTA", redespachos([False, False, False, True]), (3, "EN_CONSULTA"))

    total = 10
    print(f"\n{total - len(fallos)}/{total} PASS")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
