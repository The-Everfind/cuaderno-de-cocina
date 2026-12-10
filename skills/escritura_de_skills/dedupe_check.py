#!/usr/bin/env python3
"""Desduplicación previa a crear una skill (Sergio, 2026-12-04).
Uso: dedupe_check.py <palabras del tema...>  ·  exit 1 = candidata existente (enmendar, no crear) · 0 = sin candidata.
Regla: escritura_de_skills/SKILL.md § «Desduplicación y contradicciones».
"""
import glob, os, re, sys, unicodedata

BASES = [os.path.expanduser('~/workspace/custom-skills'), '/opt/muse/skills']
STOP = set('de la el en y o a un una los las del que se su es por para con no si'.split())

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')

def tokens(s):
    return {t for t in re.split(r'[^a-z0-9]+', norm(s)) if len(t) > 2 and t not in STOP}

def ficha(path):
    txt = open(path, encoding='utf-8', errors='replace').read(20000)
    y = os.path.join(os.path.dirname(path), 'skill.yaml')
    if os.path.isfile(y):
        txt += ' ' + open(y, encoding='utf-8', errors='replace').read(4000)
    return tokens(os.path.basename(os.path.dirname(path)) + ' ' + txt)

SINON = {'entregable': 'deliverable', 'producto': 'product', 'descripciones': 'descriptions',
         'internas': 'internal', 'interno': 'internal', 'flujo': 'flow', 'presentacion': 'presentation',
         'datos': 'data', 'compresion': 'compression', 'instrucciones': 'instructions',
         'escritura': 'writing', 'tareas': 'tasks', 'seguimiento': 'tracking', 'salud': 'health',
         'errores': 'errors', 'publicacion': 'publishing', 'foto': 'photo', 'imagen': 'image',
         'precios': 'prices', 'compras': 'shopping', 'viajes': 'travel', 'vuelos': 'flights',
         'hoteles': 'hotels', 'correo': 'email', 'calendario': 'calendar', 'contactos': 'contacts',
         'musica': 'music', 'finanzas': 'financial', 'empleo': 'jobs', 'ventas': 'sales',
         'seguridad': 'security', 'respaldo': 'backup', 'recuperacion': 'recovery'}

def main(argv):
    tema = tokens(' '.join(argv))
    tema |= {SINON[t] for t in list(tema) if t in SINON}
    if not tema:
        print('USO: dedupe_check.py <palabras del tema...>'); return 2
    cand = []
    for base in BASES:
        for path in glob.glob(os.path.join(base, '*', 'SKILL.md')):
            f = ficha(path)
            inter = tema & f
            score = len(inter) / max(1, len(tema))
            if score >= 0.34:
                cand.append((score, os.path.basename(os.path.dirname(path)), ', '.join(sorted(inter))))
    cand.sort(reverse=True)
    for score, nombre, comunes in cand[:8]:
        print(f'CANDIDATA {score:.2f}  {nombre}  [{comunes}]')
    print(f"RESULTADO: {'DUPLICADO PROBABLE — enmendar la existente, no crear' if cand else 'SIN CANDIDATA — crear procede'}")
    return 1 if cand else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
