#!/usr/bin/env python3
"""DIRECTOR del gatillo de skills (orden de Sergio, 2026-12-04).
Al arrancar una tarea, determina del mapa fijo los skills que ESA tarea
necesita (solo esos), verifica que existan y emite el manifiesto de
activacion que el observador auditara despues. Fail-closed: si un skill
requerido no existe en disco, la tarea NO arranca (exit 2).
Uso: director.py --tarea <id> [--kit <ruta-kit>] [--pieza <slug>] [--dia <YYYY-MM-DD>]
"""
import argparse, json, os, sys, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
MAPA = os.path.join(BASE, 'mapa.json')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tarea', required=True)
    ap.add_argument('--kit'); ap.add_argument('--pieza'); ap.add_argument('--dia'); ap.add_argument('--reporte')
    a = ap.parse_args()
    mapa = json.load(open(MAPA, encoding='utf-8'))
    # PASO 0 — PROTOCOLOS PRIMARIOS PRIMERO (orden de Sergio, 2026-12-04):
    pp = mapa.get('protocolos_primarios', {})
    fuente = os.path.expanduser(pp.get('fuente', '~/SOUL.md'))
    if not os.path.isfile(fuente):
        print('DIRECTOR: fuente de protocolos primarios NO encontrada:', fuente, '— tarea BLOQUEADA.'); return 2
    texto_pp = open(fuente, encoding='utf-8', errors='ignore').read()
    ausentes = [n for n in pp.get('verificar_contiene', []) if n not in texto_pp]
    if ausentes:
        print('DIRECTOR: protocolos primarios INCOMPLETOS en la fuente; faltan:', ', '.join(ausentes), '— tarea BLOQUEADA.'); return 2
    if a.tarea not in mapa['tareas']:
        print(f'DIRECTOR: tarea desconocida «{a.tarea}» — no esta en el mapa; la tarea NO arranca sin mapa.'); return 2
    t = mapa['tareas'][a.tarea]
    vistos=set(); requeridos=[]
    for s_ in mapa.get('horizontales', []) + t['skills']:
        if s_['skill'] not in vistos: vistos.add(s_['skill']); requeridos.append(s_)
    faltan = [s['skill'] for s in requeridos if not os.path.isfile(os.path.expanduser(s['ruta']))]
    if faltan:
        print('DIRECTOR: skills requeridos NO encontrados en disco:', ', '.join(faltan), '— tarea BLOQUEADA (fail-closed).'); return 2
    man = {
        'tarea': a.tarea, 'descripcion': t['descripcion'],
        'gatillado_en': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
        'kit': a.kit, 'pieza': a.pieza, 'dia': a.dia, 'reporte': a.reporte,
        'protocolos_primarios_cargados': pp.get('verificar_contiene', []),
        'skills_activados': [s['skill'] for s in requeridos],
        'evidencias_requeridas': t.get('evidencias', []),
        'estado': 'GATILLADO',
    }
    os.makedirs(os.path.join(BASE, 'runs'), exist_ok=True)
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    ruta = os.path.join(BASE, 'runs', f'{a.tarea}-{stamp}.json')
    json.dump(man, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'DIRECTOR OK — protocolos primarios cargados primero ({len(man["protocolos_primarios_cargados"])}); tarea «{a.tarea}» gatillada con {len(requeridos)} skills: ' + ', '.join(man['skills_activados']))
    print('Manifiesto:', ruta)
    return 0

if __name__ == '__main__':
    sys.exit(main())
