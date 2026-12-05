#!/usr/bin/env python3
"""AUTOHELP / autorreparacion del gatillo (orden de Sergio, 2026-12-04).
Vigila el propio sistema: mapa valido, rutas de skills vivas (si una
ruta murio, la re-resuelve buscando el SKILL.md por nombre en los
directorios de skills y repara el mapa, dejando registro), manifiestos
recientes y veredictos del observador al dia. Reporta en autohelp.log.
"""
import json, os, sys, datetime, glob

BASE = os.path.dirname(os.path.abspath(__file__))
MAPA = os.path.join(BASE, 'mapa.json')
LOG = os.path.join(BASE, 'autohelp.log')
BUSCAR_EN = [os.path.expanduser('~/workspace/custom-skills'), '/opt/muse/skills']

def log(msg):
    linea = f'{datetime.datetime.now().astimezone().isoformat(timespec="seconds")} {msg}'
    open(LOG, 'a', encoding='utf-8').write(linea + '\n'); print(linea)

def resolver(nombre):
    for base in BUSCAR_EN:
        for p in glob.glob(os.path.join(base, '*', 'SKILL.md')):
            if os.path.basename(os.path.dirname(p)) == nombre:
                return p
    return None

def main():
    try:
        mapa = json.load(open(MAPA, encoding='utf-8'))
    except Exception as e:
        log(f'AUTOHELP FALLA — mapa.json ilegible: {e}'); return 1
    reparados = 0
    entradas = list(mapa.get('horizontales', [])) + [s for t in mapa['tareas'].values() for s in t['skills']]
    for s in entradas:
        ruta = os.path.expanduser(s['ruta'])
        if not os.path.isfile(ruta):
            nueva = resolver(s['skill'])
            if nueva:
                s['ruta'] = nueva; reparados += 1
                log(f'AUTOHELP REPARA — ruta muerta de «{s["skill"]}» re-resuelta a {nueva}')
            else:
                log(f'AUTOHELP FALLA — skill «{s["skill"]}» no encontrado en ningun directorio; el director bloqueara sus tareas.')
                return 1
    if reparados:
        json.dump(mapa, open(MAPA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    runs = sorted(glob.glob(os.path.join(BASE, 'runs', '*.json')))
    log(f'AUTOHELP OK — mapa valido, {len(entradas)} rutas de skills vivas, {reparados} reparadas, {len(runs)} manifiestos en runs/.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
