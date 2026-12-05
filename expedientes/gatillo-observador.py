#!/usr/bin/env python3
"""OBSERVADOR del gatillo de skills (orden de Sergio, 2026-12-04).
Script INDEPENDIENTE del director (no comparte codigo; solo lee el mapa
y los manifiestos). Verifica que los skills gatillados se USARON de
verdad, buscando la evidencia declarada en el mapa sobre los artefactos
reales de la tarea (kit, registro de patas, cruce). Escribe veredicto
en observador.log y sale 1 si falta evidencia.
Uso: observador.py --manifiesto <runs/*.json>
"""
import argparse, json, os, re, subprocess, sys, datetime

BASE = os.path.dirname(os.path.abspath(__file__))

def veredicto(linea):
    with open(os.path.join(BASE, 'observador.log'), 'a', encoding='utf-8') as f:
        f.write(linea + '\n')
    print(linea)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--manifiesto', required=True)
    a = ap.parse_args()
    man = json.load(open(a.manifiesto, encoding='utf-8'))
    kit = man.get('kit'); pieza = man.get('pieza'); dia = man.get('dia')
    fallas = []
    for ev in man.get('evidencias_requeridas', []):
        tipo = ev['tipo']; nombre = ev['nombre']
        if tipo == 'json_valido':
            ruta = os.path.join(kit or '', ev['archivo'])
            try: json.load(open(ruta, encoding='utf-8'))
            except Exception as e: fallas.append(f'{nombre}: JSON invalido o ausente ({e})')
        elif tipo == 'foto_no_repetida':
            import glob, hashlib
            fotos = glob.glob(os.path.join(kit or '', ev['archivo'] + '-*.jpg'))
            if not fotos: fallas.append(f'{nombre}: no hay foto sellada en el kit')
            else:
                h = hashlib.sha256(open(fotos[0], 'rb').read()).hexdigest()
                otros = [p for p in glob.glob(os.path.expanduser('~/workspace/goals/daily-linkedin-tech-news-post/hidden_files/kit-linkedin-*/foto-linkedin-*.jpg')) if not p.startswith(kit or '___')]
                if any(hashlib.sha256(open(p, 'rb').read()).hexdigest() == h for p in otros):
                    fallas.append(f'{nombre}: la foto ya se uso en otro kit (hash repetido)')
        elif tipo in ('archivo_contiene', 'archivo_no_contiene'):
            nombre_archivo = man.get('reporte') if ev['archivo'] == 'REPORTE' else ev['archivo']
            ruta = os.path.join(kit or '', nombre_archivo or '')
            if not os.path.isfile(ruta):
                fallas.append(f'{nombre}: falta el archivo {ev["archivo"]}'); continue
            texto = open(ruta, encoding='utf-8', errors='ignore').read()
            if tipo == 'archivo_no_contiene':
                texto = re.split(r'##\s*REPUBLICACI', texto)[0]
            hit = re.search(ev['patron'], texto, re.I)
            if tipo == 'archivo_contiene' and not hit: fallas.append(f'{nombre}: patron no encontrado en {ev["archivo"]}')
            if tipo == 'archivo_no_contiene':
                activa = [ln for ln in texto.split('\n') if re.search(ev['patron'], ln, re.I)
                          and not re.search(r'anulada|rechazad|superseded|prohibid|borrada', ln, re.I)]
                if activa: fallas.append(f'{nombre}: declaracion ACTIVA prohibida en {ev["archivo"]}: {activa[0][:90]}')
        elif tipo == 'registro_patas':
            reg = json.load(open(os.path.expanduser('~/workspace/session-guardian/state/patas.json'), encoding='utf-8'))
            ok = any(e.get('pieza_id') == pieza and e.get('dia') == dia and e.get('pata') == ev['pata']
                     and (e.get('permalink') or e.get('desviacion')) for e in reg)
            if not ok: fallas.append(f'{nombre}: sin entrada valida en patas.json para {pieza}/{dia}')
        elif tipo == 'aviso_sergio':
            aviso = man.get('aviso_sergio')
            if not (isinstance(aviso, str) and aviso.strip()):
                fallas.append(f'{nombre}: cierre sin aviso a Sergio registrado en el manifiesto (regla general 2026-12-04)')
        elif tipo == 'panel_declarado':
            pid = man.get('panel_task_id')
            if not ((isinstance(pid, int) and pid > 0) or (isinstance(pid, str) and pid.strip().isdigit() and int(pid.strip()) > 0)):
                fallas.append(f'{nombre}: encargo sin declaracion en el Panel de tareas pendientes registrada en el manifiesto (panel_task_id ausente; regla general 2026-12-04)')
        elif tipo == 'formato_sergio':
            ent = man.get('entrega_sergio')
            if not (isinstance(ent, dict) and isinstance(ent.get('referencia'), str) and ent['referencia'].strip() and ent.get('archivo')):
                fallas.append(f'{nombre}: entrega a Sergio sin registro verificable en el manifiesto (campo entrega_sergio con referencia y archivo; regla Sergio 2026-12-04)')
            else:
                ruta_ent = ent['archivo'] if os.path.isabs(ent['archivo']) else os.path.join(kit or '', ent['archivo'])
                if not os.path.isfile(ruta_ent):
                    fallas.append(f'{nombre}: archivo de la entrega a Sergio no encontrado: {ent["archivo"]}')
                else:
                    lineas = [ln.rstrip() for ln in open(ruta_ent, encoding='utf-8', errors='ignore').read().split('\n') if ln.strip()]
                    if len(lineas) < 3:
                        fallas.append(f'{nombre}: la entrega a Sergio no es un bloque esquematico (menos de 3 lineas con contenido)')
                    else:
                        muro = [ln for ln in lineas if len(ln) > 600]
                        prosa = [ln for ln in lineas if len(ln) > 160]
                        if muro: fallas.append(f'{nombre}: la entrega a Sergio contiene un muro de prosa (linea de {len(muro[0])} caracteres); rige data_presentation: esquematico')
                        elif len(prosa) * 3 > len(lineas): fallas.append(f'{nombre}: la entrega a Sergio es mayoritariamente prosa ({len(prosa)}/{len(lineas)} lineas largas); rige data_presentation: una idea por renglon')
                        total = ent.get('total')
                        if not (isinstance(total, int) and total > 0):
                            fallas.append(f'{nombre}: la entrega a Sergio no declara su total (campo entrega_sergio.total); rige data_presentation: data COMPLETA con total declarado N de N, destacar nunca es omitir (regla Sergio 2026-12-04)')
                        elif f'{total} de {total}' not in '\n'.join(lineas):
                            fallas.append(f'{nombre}: la entrega a Sergio no declara el total «{total} de {total}» en su texto; la completitud no es comprobable')
                        destacados = [s for s in re.findall(r'\*\*(.+?)\*\*', '\n'.join(lineas), re.S) if re.search(r'\d', s)]
                        if len(destacados) > 5:
                            fallas.append(f'{nombre}: la entrega a Sergio destaca {len(destacados)} cifras en negrita (maximo 5 por vista; regla 3 de data_presentation — falla 21, 2026-12-04)')
        elif tipo == 'sin_descripciones_internas':
            archivos = man.get('archivos_producto') or []
            if not archivos:
                fallas.append(f'{nombre}: manifiesto sin archivos_producto declarados')
            else:
                rutas = [a if os.path.isabs(a) else os.path.join(kit or '', a) for a in archivos]
                r = subprocess.run(['python3', os.path.expanduser('~/workspace/custom-skills/deliverable_spec_gate/sin_descripciones_internas.py')] + rutas,
                                   capture_output=True, text=True)
                if r.returncode != 0:
                    fallas.append(f'{nombre}: compuerta sin_descripciones_internas FALLA: ' + (r.stdout.strip().splitlines() or [''])[-1][:120])
        elif tipo == 'cruce_ok':
            r = subprocess.run(['python3', os.path.expanduser('~/workspace/goals/daily-linkedin-tech-news-post/hidden_files/guardian_cruce.py'), '--dia', dia or ''],
                               capture_output=True, text=True)
            if r.returncode != 0: fallas.append(f'{nombre}: guardian_cruce exit {r.returncode}')
    ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    if fallas:
        veredicto(f'{ts} OBSERVADOR FALLA — tarea {man["tarea"]} pieza {pieza}: ' + ' · '.join(fallas))
        return 1
    veredicto(f'{ts} OBSERVADOR CUMPLE — tarea {man["tarea"]} pieza {pieza}: {len(man.get("evidencias_requeridas", []))} evidencias verificadas, skills aplicados.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
