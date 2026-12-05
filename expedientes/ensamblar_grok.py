#!/usr/bin/env python3
"""Ensambla la entrega completa de Grok: 20 piezas del manifiesto + delta.

Manifiesto (acta-distribucion-panel-2026-12-01.md): partes 1-4 = skills
vigilancia_de_silencio, cola_de_publicacion_verificada, integridad_normativa,
regresion_y_promocion_de_controles; partes 5-17 en distribucion/;
pieza 18 = paso 3 reglas de la sala; 19 = paso 4 reglas nuevas del board;
20 = paso 5 prueba de lectura del repo. Delta: board_cinco v4 vigente +
distribucion_optima vigente + aviso de cambios posteriores al paquete.
"""
import os
import shutil

BASE = os.path.expanduser("~/workspace/board-arquitectura")
OUT = os.path.join(BASE, "distribucion", "grok")
os.makedirs(OUT, exist_ok=True)

HDR = (
    "ENTREGA A GROK — Pieza {n} de 20 del paquete de alta del board "
    "(+ un delta al final). Acusa recibo SOLO con: «Recibida pieza {n} de 20 — "
    "{titulo}». El paquete completo forma una sola optimización: no ejecutes "
    "nada hasta recibir la pieza 20 y el delta.\n\n"
)
HDR_DELTA = (
    "ENTREGA A GROK — Delta {n} de {total} (actualización posterior al "
    "paquete; reemplaza lo que contradiga en las piezas). Acusa recibo SOLO "
    "con: «Recibido delta {n} de {total} — {titulo}».\n\n"
)

piezas = []  # (titulo, ruta_origen)
for nombre in ("vigilancia_de_silencio", "cola_de_publicacion_verificada",
               "integridad_normativa", "regresion_y_promocion_de_controles"):
    piezas.append((f"skill {nombre}",
                   os.path.expanduser(f"~/workspace/custom-skills/{nombre}/SKILL.md")))
dist = os.path.join(BASE, "distribucion")
for f in sorted(os.listdir(dist)):
    if f.startswith("parte") and f.endswith(".md"):
        piezas.append((f[8:-3].replace("-", " "), os.path.join(dist, f)))
pasos = os.path.join(BASE, "hidden_files", "distribucion-pasos")
piezas.append(("paso 3 — reglas de la sala", os.path.join(pasos, "paso3-reglas-sala.md")))
piezas.append(("paso 4 — reglas nuevas del board", os.path.join(pasos, "paso4-reglas-nuevas-board.md")))
piezas.append(("paso 5 — prueba de lectura del repo", os.path.join(pasos, "paso5-prueba-lectura.md")))

assert len(piezas) == 20, len(piezas)
for i, (titulo, ruta) in enumerate(piezas, 1):
    with open(ruta, encoding="utf-8") as f:
        cuerpo = f.read()
    destino = os.path.join(OUT, f"pieza-{i:02d}-de-20.md")
    with open(destino, "w", encoding="utf-8") as f:
        f.write(HDR.format(n=i, titulo=titulo) + cuerpo)
    print(f"{destino} ({len((HDR.format(n=i, titulo=titulo) + cuerpo).encode('utf-8'))} B)")

# Delta: skills vigentes que cambiaron tras el paquete + aviso de cambios.
deltas = [
    ("skill board_cinco_principales — armado v4 vigente",
     os.path.expanduser("~/workspace/custom-skills/board_cinco_principales/SKILL.md")),
    ("skill distribucion_optima_al_board — vigente",
     os.path.expanduser("~/workspace/custom-skills/distribucion_optima_al_board/SKILL.md")),
]
aviso = """# Aviso de cambios posteriores al paquete (2026-12-01) — para Grok

1. BAJAS (orden de Sergio, 2026-12-01; excepción expresa a «ninguna IA se elimina», solo estos asientos): Copilot, GLM (Z.ai) y Qwen están FUERA de todos los sistemas — sin asiento, sin rol, fuera de toda cadena. Kimi también está de baja (2026-11-30); su asiento sigue vacante.
2. ALTA: Groq entró como relevo API $0 de la cadena 5 (Cohere → Groq → Muse), verificado por los seis puntos, puntaje 8,13 (Nivel 1), uso restringido a votos y consultas cortas.
3. MINI BOARD: lo forman Gemini, ChatGPT y Muse como miembros con voto; Jarvis dirige y evalúa fuera del voto. Principio rector: RAPIDEZ — cada ronda corre por la vía más rápida de cada asiento.
4. GEMINI API GRATUITA: existe el conector custom.gemini-gratis (gratuito); la API de Gemini NO lee URLs — sus actualizaciones de skills siguen por su web con el comando al repo; la API es para votos y consultas cortas. El conector de pago custom.gemini queda FUERA del flujo (saldo agotado; orden de Sergio: no recargar).
5. REGLA DE LECTURA DE SKILLS (2026-12-01): las actualizaciones van primero al repositorio, la skill cambiada COMPLETA, nunca deltas; a quien lee el repo se le manda solo el comando con la URL; a quien no lo lee (tu caso, por texto pegado) se le manda el texto completo de la skill que cambió.
6. TU FICHA: Grok — árbitro de artículos, puntaje 4,12 (Nivel 3) mientras duró el bloqueo; MiniMax te reemplaza al 100 % en operación desde el 2026-11-30 por el principio de que ninguna IA es irremplazable. Con esta entrega quedas ADHERIDO a la sala de debate como miembro pleno; entras al pool de cobertura cuando se te convoque. Tu límite gratuito era la única causa de este pendiente: esta entrega lo cierra.
7. REPOSITORIO: la versión vigente de cada skill es la del repo (github.com/The-Everfind/cuaderno-de-cocina). Si en el futuro puedes abrir URLs, la lectura se verifica citando la frase ancla exacta del expediente de prueba.
"""
for i, (titulo, ruta) in enumerate(deltas, 1):
    with open(ruta, encoding="utf-8") as f:
        cuerpo = f.read()
    destino = os.path.join(OUT, f"delta-{i:02d}.md")
    with open(destino, "w", encoding="utf-8") as f:
        f.write(HDR_DELTA.format(n=i, total=3, titulo=titulo) + cuerpo)
    print(f"{destino} ({len((HDR_DELTA.format(n=i, total=3, titulo=titulo) + cuerpo).encode('utf-8'))} B)")
destino = os.path.join(OUT, "delta-03.md")
with open(destino, "w", encoding="utf-8") as f:
    f.write(HDR_DELTA.format(n=3, total=3, titulo="aviso de cambios posteriores al paquete") + aviso)
print(f"{destino} ({len((HDR_DELTA.format(n=3, total=3, titulo='aviso') + aviso).encode('utf-8'))} B)")
print("OK — carpeta:", OUT)
