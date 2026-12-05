#!/usr/bin/env python3
"""SILENCIO — cruce de instrucciones recibidas contra manifiestos abiertos
(orden de Sergio, 2026-12-04: cerrar el hueco de silencio de la cadena de
vigilancia; skill rectora: vigilancia_de_silencio — detectar lo que NO ocurrio).

El observador del gatillo y el vigia del arbitro solo revisan los manifiestos
que EXISTEN. Este script revisa el otro lado: enumera las instrucciones de
Sergio de las ultimas 24 h y marca FALLA por cada encargo no trivial que no
abrio manifiesto en ninguna de las tres fuentes:
  - gatillo:   ~/workspace/gatillo-skills/runs/*.json        (director.py)
  - arbitro:   ~/workspace/arbitro-de-proceso/manifiestos-{activos,cerrados}/*.json
  - panel:     registro de tareas del panel, SOLO si es legible como archivo
               (hoy: space_data/panel-de-tareas-pendientes no trae registro;
               las fichas viven en la base del artefacto y no se leen directo)

FUENTE DE INSTRUCCIONES (decision con evidencia, 2026-12-04): un script no
tiene acceso a la base de datos de Muse (sin psql/psycopg en la VM) y las
vistas con barrera de muse.db (runtime.messages, runtime.events,
agent.context_items) agotan el timeout de sentencia (3 s) en cualquier
filtro por ventana; runtime.requests responde pero no trae el texto. Por eso
este script lee la entrada de un archivo que la pasada ejecutora refresca en
cada corrida desde el registro de chats:

  silencio-entrada.json — lista de {"ts": ISO-UTC, "chat": id, "texto": "..."}
  con el campo "generado_en" (ISO-UTC) al tope: {"generado_en": ..., "mensajes": [...]}

Si la entrada falta o tiene mas de 15 minutos, el propio script lo asienta
como FALLA (la ausencia de la entrada tambien es un silencio) y sale 2
(fail-closed, mismo criterio que director.py). Para replays historicos se
admite --permitir-entrada-vieja, declarado en la salida.

SALIDAS (formatos existentes de la casa, ninguno paralelo):
  - silencio-reporte.md      reporte de la pasada (se sobrescribe)
  - silencio-registro.jsonl  registro append-only de FALLAs (estilo
                             vigia-registro.jsonl), con deduplicacion por
                             clave: una instruccion ya asentada no se
                             re-asienta en pasadas siguientes
  - observador.log           una linea por FALLA NUEVA, en el formato del
                             observador: "ISO SILENCIO FALLA — ..."

Exit: 0 sin FALLAs nuevas · 1 con FALLAs nuevas · 2 entrada invalida/vieja.
Uso: python3 silencio.py [--entrada ruta] [--ventana-horas 24]
     [--permitir-entrada-vieja]
"""
import argparse, hashlib, json, os, re, sys, unicodedata
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BASE = os.path.dirname(os.path.abspath(__file__))
ARB = os.path.expanduser('~/workspace/arbitro-de-proceso')
PANEL_DATA = os.path.expanduser('~/workspace/space_data/panel-de-tareas-pendientes')
PT = ZoneInfo('America/Los_Angeles')
GRUPO_SEG = 120          # fragmentos de un mismo dictado (voz) se agrupan
GRUPO_MAX_SEG = 240      # una unidad no abarca mas de 4 min de dictado
GRUPO_MAX_MSG = 6        # ni mas de 6 fragmentos
VENTANA_ANTES_MIN = 5    # tolerancia de reloj al abrir el manifiesto
VENTANA_DESPUES_MIN = 45 # el manifiesto nace al recibir la instruccion

STOP = set('''de la el en y a los del las un una con por para que no se su al es lo como mas pero sus le ya o este esta esto
esto eso esa ese eso si mi me te tu yo el ella nosotros ustedes les las los unas unos sobre entre cuando tambien era muy sin
sobre hasta desde donde mientras porque aunque entonces luego despues antes ahora aqui ahi alli asi bien mal solo sola
quiero saber'''.split())

SALUDO_ACK = set('hola buenas gracias ok okay ya si bueno perfecto claro entendido dale va listo bien entonces órale orale ajá aja gracias'.split())

# Marcadores de encargo: verbos en imperativo/infinitivo y formulas de orden.
MARCADORES = [
    r'\btienes que\b', r'\btiene que\b', r'\bhay que\b', r'\bquiero que\b',
    r'\bnecesito que\b', r'\bdebes\b', r'\bdebe (ser|estar|tener|ir|quedar)\b',
    r'\bpon\w*\b', r'\bhaz\w*\b', r'\bcrea\w*\b', r'\bconstruy\w*\b',
    r'\brevis\w*\b', r'\bcorrig\w*\b', r'\bcorrej\w*\b', r'\baplic\w*\b',
    r'\bimplement\w*\b', r'\bbusc\w*\b', r'\benv[ií]\w*\b', r'\bmand\w*\b',
    r'\bpublic\w*\b', r'\babr\w*\b', r'\bmuestr\w*\b', r'\bentr\w*\b',
    r'\bcopi\w*\b', r'\bdej\w*\b', r'\bregistr\w*\b', r'\bagreg\w*\b',
    r'\ba[ñn]ad\w*\b', r'\bcambi\w*\b', r'\bquit\w*\b', r'\bsub\w*\b',
    r'\bbaj\w*\b', r'\bverific\w*\b', r'\bcomprob\w*\b', r'\bllam\w*\b',
    r'\bescrib\w*\b', r'\bredact\w*\b', r'\bprepar\w*\b', r'\bejecut\w*\b',
    r'\bprend\w*\b', r'\bactiv\w*\b', r'\bborr\w*\b', r'\belimin\w*\b',
    r'\bguard\w*\b', r'\busa\w*\b', r'\buse\w*\b', r'\busar\b', r'\busando\b',
    r'\bdil\w*\b', r'\bponlo\b', r'\bponla\b', r'\bhazlo\b',
]
CONVERSACIONALES = [r'\bexplic\w*\b', r'\bdime\b', r'\bcuent\w*\b', r'\bexplicame\b']
INTERROGATIVOS = set('qué cómo cuándo dónde cuál quién quiénes cuánto cuánta por es está tienes puedes podría podrías hay son era'.split())


def norm(s):
    s = unicodedata.normalize('NFD', (s or '').lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def tokens(s):
    return {t for t in re.findall(r'[a-z0-9]{4,}', norm(s)) if t not in STOP}


def parse_ts(v):
    if isinstance(v, (int, float)):
        return datetime.fromtimestamp(v / 1000.0, tz=timezone.utc)
    return datetime.fromisoformat(str(v).replace('Z', '+00:00'))


def agrupar(mensajes):
    """Agrupa fragmentos del mismo dictado: mismo chat, hueco <= GRUPO_SEG."""
    mensajes = sorted(mensajes, key=lambda m: (m['chat'], m['_ts']))
    unidades = []
    for m in mensajes:
        if (unidades and unidades[-1]['chat'] == m['chat']
                and (m['_ts'] - unidades[-1]['fin']).total_seconds() <= GRUPO_SEG
                and (m['_ts'] - unidades[-1]['inicio']).total_seconds() <= GRUPO_MAX_SEG
                and unidades[-1]['n'] < GRUPO_MAX_MSG):
            u = unidades[-1]
            u['fin'] = m['_ts']; u['texto'] += ' ' + m['texto']; u['n'] += 1
        else:
            unidades.append({'chat': m['chat'], 'inicio': m['_ts'], 'fin': m['_ts'],
                             'texto': m['texto'], 'n': 1})
    return unidades


def clasificar(u):
    """Exenciones de la compuerta de skills: saludo, confirmacion de una
    palabra, pregunta de aclaracion. Todo lo demas con marcador de encargo
    es ENCARGO; la declaracion sin marcador no ordena trabajo: exenta."""
    texto = u['texto'].strip()
    t = norm(texto)
    palabras = re.findall(r'[a-záéíóúñü]+', t)
    if palabras and all(p in SALUDO_ACK for p in palabras):
        return 'EXENTA', 'saludo/confirmacion'
    es_pregunta = ('?' in texto) or (palabras and palabras[0] in INTERROGATIVOS)
    if any(re.search(p, t) for p in CONVERSACIONALES) and len(palabras) <= 8 and not es_pregunta is None:
        pass  # lo conversacional corto se decide abajo con el resto
    marcador = next((p for p in MARCADORES if re.search(p, t)), None)
    if es_pregunta and not marcador:
        return 'EXENTA', 'pregunta sin encargo'
    if marcador:
        # pedido conversacional corto (explicame / dime) no es encargo de flujo
        if len(palabras) <= 6 and any(re.search(p, t) for p in CONVERSACIONALES) \
                and not re.search(r'\b(tienes que|hay que|quiero que|necesito que)\b', t):
            return 'EXENTA', 'pedido conversacional'
        return 'ENCARGO', f'marcador {marcador}'
    if es_pregunta:
        return 'EXENTA', 'pregunta sin encargo'
    return 'EXENTA', 'declaracion sin verbo de encargo'


def cargar_manifiestos():
    mans = []
    for ruta in sorted(os.path.join(BASE, 'runs')):
        pass
    import glob
    for ruta in sorted(glob.glob(os.path.join(BASE, 'runs', '*.json'))):
        try:
            d = json.load(open(ruta, encoding='utf-8'))
            ts = parse_ts(d.get('gatillado_en') or os.path.getmtime(ruta))
            mans.append({'fuente': 'gatillo', 'id': os.path.basename(ruta), 'ts': ts,
                         'tokens': tokens(' '.join(str(d.get(k) or '') for k in
                                     ('tarea', 'descripcion', 'kit', 'reporte', 'pieza')))})
        except Exception:
            continue
    for sub in ('manifiestos-activos', 'manifiestos-cerrados'):
        for ruta in sorted(glob.glob(os.path.join(ARB, sub, '*.json'))):
            try:
                d = json.load(open(ruta, encoding='utf-8'))
                ts = None
                for k in ('gatillado_en', 'creado_en', 'fecha', 'inicio'):
                    if d.get(k):
                        ts = parse_ts(d[k]); break
                if ts is None:
                    ts = datetime.fromtimestamp(os.path.getmtime(ruta), tz=timezone.utc)
                pasos = ' '.join(p.get('nombre', '') for p in d.get('pasos', []) if isinstance(p, dict))
                mans.append({'fuente': 'arbitro', 'id': os.path.basename(ruta), 'ts': ts,
                             'tokens': tokens(' '.join([str(d.get('tarea_id') or ''),
                                                        str(d.get('tarea') or ''),
                                                        str(d.get('acta') or ''), pasos]))})
            except Exception:
                continue
    return mans


def panel_legible():
    """El registro del panel solo se cruza si existe como archivo legible."""
    import glob
    rutas = [r for r in glob.glob(os.path.join(PANEL_DATA, '**', '*.json'), recursive=True)
             if '.previews' not in r]
    return rutas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--entrada', default=os.path.join(BASE, 'silencio-entrada.json'))
    ap.add_argument('--ventana-horas', type=float, default=24.0)
    ap.add_argument('--permitir-entrada-vieja', action='store_true')
    a = ap.parse_args()
    ahora = datetime.now(timezone.utc)
    iso = ahora.isoformat(timespec='seconds')

    def falla_propia(msg):
        linea = f'{iso} SILENCIO FALLA — {msg}'
        with open(os.path.join(BASE, 'observador.log'), 'a', encoding='utf-8') as f:
            f.write(linea + '\n')
        print(linea)
        return 2

    if not os.path.isfile(a.entrada):
        return falla_propia(f'entrada de instrucciones ausente: {a.entrada} — sin entrada no hay cruce (fail-closed)')
    try:
        datos = json.load(open(a.entrada, encoding='utf-8'))
        mensajes_raw = datos['mensajes'] if isinstance(datos, dict) else datos
        generado = parse_ts(datos['generado_en']) if isinstance(datos, dict) and datos.get('generado_en') \
            else datetime.fromtimestamp(os.path.getmtime(a.entrada), tz=timezone.utc)
    except Exception as e:
        return falla_propia(f'entrada de instrucciones ilegible ({e})')
    edad_min = (ahora - generado).total_seconds() / 60.0
    if edad_min > 15 and not a.permitir_entrada_vieja:
        return falla_propia(f'entrada de instrucciones vieja: {edad_min:.0f} min (>15) — la pasada no refresco la entrada')

    mensajes = []
    for m in mensajes_raw:
        try:
            ts = parse_ts(m['ts'])
        except Exception:
            continue
        if (ahora - ts).total_seconds() <= a.ventana_horas * 3600 and ts <= ahora:
            mensajes.append({'ts': m['ts'], 'chat': str(m.get('chat', '?')),
                             'texto': str(m.get('texto', '')).strip(), '_ts': ts})
    unidades = agrupar(mensajes)
    mans = cargar_manifiestos()
    panel = panel_legible()

    reg_ruta = os.path.join(BASE, 'silencio-registro.jsonl')
    ya = set()
    if os.path.isfile(reg_ruta):
        for ln in open(reg_ruta, encoding='utf-8'):
            try:
                ya.add(json.loads(ln)['clave'])
            except Exception:
                continue

    fallas_nuevas, resultados = [], []
    for u in unidades:
        clase, motivo = clasificar(u)
        fila = {'inicio': u['inicio'], 'fin': u['fin'], 'chat': u['chat'],
                'texto': u['texto'], 'clase': clase, 'motivo': motivo, 'manifiesto': None}
        if clase == 'ENCARGO':
            toks = tokens(u['texto'])
            desde = u['inicio'] - timedelta(minutes=VENTANA_ANTES_MIN)
            hasta = u['fin'] + timedelta(minutes=VENTANA_DESPUES_MIN)
            for man in mans:
                if desde <= man['ts'] <= hasta:
                    comunes = toks & man['tokens']
                    if len(comunes) >= 2 or any(len(t) >= 8 for t in comunes):
                        fila['manifiesto'] = f"{man['fuente']}:{man['id']}"
                        break
            if not fila['manifiesto']:
                clave = hashlib.sha1(f"{u['chat']}|{u['inicio'].isoformat()}|{u['texto']}".encode()).hexdigest()[:12]
                fila['clave'] = clave
                if clave not in ya:
                    fallas_nuevas.append(fila)
        resultados.append(fila)

    # Asiento de FALLAs nuevas: registro JSONL + linea en observador.log
    if fallas_nuevas:
        with open(reg_ruta, 'a', encoding='utf-8') as f:
            for fila in fallas_nuevas:
                f.write(json.dumps({'ts': iso, 'clave': fila['clave'], 'chat': fila['chat'],
                                    'inicio': fila['inicio'].isoformat(),
                                    'extracto': fila['texto'][:160]}, ensure_ascii=False) + '\n')
        with open(os.path.join(BASE, 'observador.log'), 'a', encoding='utf-8') as f:
            for fila in fallas_nuevas:
                hora_pt = fila['inicio'].astimezone(PT).strftime('%H:%M')
                f.write(f"{iso} SILENCIO FALLA — instrucción sin manifiesto (chat {fila['chat']}, "
                        f"{hora_pt} PT): «{fila['texto'][:110]}» · revisados {len(mans)} manifiestos "
                        f"(gatillo + árbitro); panel: {'registro legible' if panel else 'sin registro legible como archivo'}\n")

    encargos = [r for r in resultados if r['clase'] == 'ENCARGO']
    cubiertos = [r for r in encargos if r['manifiesto']]
    sin_man = [r for r in encargos if not r['manifiesto']]
    exentas = [r for r in resultados if r['clase'] == 'EXENTA']

    def hh(ts):
        return ts.astimezone(PT).strftime('%H:%M')

    lineas = [f'# Silencio — cruce de instrucciones contra manifiestos',
              f'Pasada: {iso} · ventana {a.ventana_horas:g} h · entrada generada {generado.isoformat(timespec="seconds")} '
              f'({edad_min:.0f} min){"" if not a.permitir_entrada_vieja else " · replay con entrada vieja permitida"}',
              f'Mensajes de Sergio en la entrada: {len(mensajes)} · unidades tras agrupar fragmentos (≤{GRUPO_SEG}s): {len(unidades)}',
              f'Manifiestos cruzados: {len(mans)} (gatillo runs/ + árbitro activos/cerrados) · '
              f'panel: {"registro legible (" + str(len(panel)) + " archivos)" if panel else "SIN registro legible como archivo — las fichas viven en la base del artefacto; no se cruza"}',
              f'Encargos no triviales: {len(encargos)} · con manifiesto: {len(cubiertos)} · SIN manifiesto: {len(sin_man)} '
              f'(nuevas asentadas hoy: {len(fallas_nuevas)}) · exentas (compuerta): {len(exentas)}',
              '']
    for r in resultados:
        marca = 'EXENTA' if r['clase'] == 'EXENTA' else ('CUBIERTA' if r['manifiesto'] else 'FALLA')
        extra = f" → {r['manifiesto']}" if r['manifiesto'] else (f" ({r['motivo']})" if r['clase'] == 'EXENTA' else '')
        lineas.append(f"- [{marca}] {hh(r['inicio'])} PT · chat {r['chat']} · «{r['texto'][:130]}»{extra}")
    reporte = '\n'.join(lineas) + '\n'
    with open(os.path.join(BASE, 'silencio-reporte.md'), 'w', encoding='utf-8') as f:
        f.write(reporte)
    print(reporte)
    return 1 if fallas_nuevas else 0


if __name__ == '__main__':
    sys.exit(main())
