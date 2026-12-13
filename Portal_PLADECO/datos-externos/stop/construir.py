#!/usr/bin/env python3
"""Arma Portal_PLADECO/stop-rengo.json a partir de una captura cruda de stop.carabineros.cl (v45.431 · [stop]).

    python3 Portal_PLADECO/datos-externos/stop/construir.py \
        Portal_PLADECO/datos-externos/stop/crudo-2026-12-12.json Portal_PLADECO/stop-rengo.json

La captura cruda se obtiene con capturar-en-consola.js (ver LEEME.md): el sitio tiene protección contra
robots, así que la consulta se hace desde el navegador, como cualquier visitante, y no con un script.

Reglas: el script no corrige cifras. Copia los valores del sitio, suma los subtotales que el propio sitio
muestra (robos, total) y calcula el umbral con la misma fórmula que usa la página; contrasta ambos contra el
texto que la página mostró en pantalla y se detiene si no calzan.

Ojo con los nombres de campo del sitio: están cruzados. En las respuestas, los campos «…PastYear» traen el
año de la semana consultada y los «…ThisYear» el año anterior (así los rotula la propia tabla del sitio:
semana 48/2026 → columna 2025 = ThisYear, columna 2026 = PastYear). Aquí se llaman `sel` y `ant`.
"""
import json, math, re, sys

SRC, DST = sys.argv[1], sys.argv[2]
LIMITE = sys.argv[3] if len(sys.argv) > 3 else None
C = json.load(open(SRC, encoding='utf-8'))

DELITOS = [  # id del sitio, nombre para el portal, grupo que usa el sitio
    (1, 'Homicidios', 'violentos'), (2, 'Violaciones', 'violentos'), (3, 'Lesiones', 'violentos'),
    (4, 'Robo con violencia', 'robo_violencia'), (5, 'Robo con intimidación', 'robo_violencia'),
    (6, 'Robo por sorpresa', 'robo_violencia'), (7, 'Robo violento de vehículo', 'robo_violencia'),
    (8, 'Robo de vehículo', 'robo_fuerza'), (9, 'Robo de objeto de o desde vehículo', 'robo_fuerza'),
    (10, 'Robo en lugar habitado', 'robo_fuerza'), (11, 'Robo en lugar no habitado', 'robo_fuerza'),
    (12, 'Otros robos con fuerza', 'robo_fuerza'), (13, 'Hurtos', 'hurtos')]
IDS = [d[0] for d in DELITOS]


def fila(rows, cid):
    for r in rows:
        if r['crimeId'] == cid:
            return r
    return None


def n(r, campo):
    return int(r[campo]) if r is not None else 0  # el sitio omite la fila cuando no hay casos en ningún año


def tabla(rows):
    """[sem ant, sem sel, 28d ant, 28d sel, año ant, año sel] por delito."""
    return [[n(fila(rows, c), 'lastWeekThisYear'), n(fila(rows, c), 'lastWeekPastYear'),
             n(fila(rows, c), 'lastMonthThisYear'), n(fila(rows, c), 'lastMonthPastYear'),
             n(fila(rows, c), 'currentYearThisYear'), n(fila(rows, c), 'currentYearPastYear')] for c in IDS]


S48 = C['semana_ref']
SEM_N, SEL = int(C['semana_ref_id'][0].split()[1]), int(C['semana_ref_id'][1])  # semana y año de referencia
texto = next(o for o in C['semanas_disponibles'] if o.startswith('SEMANA %02d/%d' % (SEM_N, SEL)))
m = re.search(r'del (\d\d)-(\d\d)-(\d{4}) al (\d\d)-(\d\d)-(\d{4})', texto)
out = {
    'meta': {
        'fuente': 'Carabineros de Chile · plataforma STOP (Sistema Táctico de Operación Policial)',
        'url': 'https://stop.carabineros.cl/',
        'extraccion': C['extraccion'],
        'semana': {'n': SEM_N, 'ano': SEL, 'desde': '%s-%s-%s' % (m.group(3), m.group(2), m.group(1)),
                   'hasta': '%s-%s-%s' % (m.group(6), m.group(5), m.group(4))},
        'unidad': C['unidad'], 'prefectura': C['prefectura'], 'zona': C['zona'],
        'ano_sel': SEL, 'ano_ant': SEL - 1,
    },
    'delitos': [{'id': i, 'n': nom, 'g': g} for i, nom, g in DELITOS],
    'tablas': {'casos': tabla(S48['unidad_casos']), 'detenciones': tabla(S48['unidad_detenciones']),
               'detenidos': tabla(S48['unidad_detenidos'])},
    'comparacion': {'unidad': tabla(S48['unidad_casos']), 'prefectura': tabla(S48['prefectura_casos']),
                    'zona': tabla(S48['zona_casos']), 'nacional': tabla(S48['nacional_casos'])},
}

# ---- umbrales (2021–2026, año a la fecha) con la fórmula de la página ----
U = S48['unidad_umbrales']
ufilas = [[n(fila(U, c), 'ano20%d' % a) for a in range(15, 21)] for c in IDS]


def umbral(v):
    pesos = [1, 2, 3, 4, 5]
    med = sum(x * p for x, p in zip(v[:5], pesos)) / 15
    var = sum((x - med) ** 2 * p for x, p in zip(v[:5], pesos)) / 15
    de = math.sqrt(var)
    return round((v[5] - med) / de, 2) if de else None


out['umbrales'] = {'anos': list(range(SEL - 5, SEL + 1)), 'filas': ufilas, 'z': [umbral(v) for v in ufilas]}
tot_u = [sum(f[i] for f in ufilas) for i in range(6)]
out['umbrales']['total'] = tot_u
out['umbrales']['z_total'] = umbral(tot_u)

# contraste con lo que la página mostró en pantalla (si la captura trae el texto de la ficha de umbrales)
pant = re.sub(r'\s+', ' ', C.get('umbrales_texto_en_pantalla') or '')


def miles(x):
    return format(x, ',d').replace(',', '.')


if pant:
    esperado = 'TOTAL ' + ' '.join(miles(x) for x in tot_u) + ' ' + ('%g' % out['umbrales']['z_total'])
    assert esperado in pant, ('umbrales: el total no calza con la pantalla', esperado)
    les = ufilas[2]
    assert ('LESIONES ' + ' '.join(miles(x) for x in les) + ' ' + ('%g' % out['umbrales']['z'][2])) in pant
else:
    print('aviso: sin texto de pantalla; no se contrastaron los umbrales', file=sys.stderr)
# los dos últimos años de los umbrales son los mismos «año a la fecha» de la tabla de casos
for i in range(13):
    assert ufilas[i][4] == out['tablas']['casos'][i][4] and ufilas[i][5] == out['tablas']['casos'][i][5]

# ---- series por semana (consulta de cada semana, año de la semana = campos PastYear) ----
Q = {}
for k, rows in C['casos_por_semana'].items():
    mm = re.match(r'SEMANA (\d+)@(\d+)', k)
    Q.setdefault(int(mm.group(2)), {})[int(mm.group(1))] = rows
semanal, acumulado = {}, {}
for ano in sorted(Q):
    sems = sorted(Q[ano])
    assert sems == list(range(1, len(sems) + 1)), ano
    semanal[str(ano)] = [[n(fila(Q[ano][w], c), 'lastWeekPastYear') for w in sems] for c in IDS]
    acumulado[str(ano)] = [[n(fila(Q[ano][w], c), 'currentYearPastYear') for w in sems] for c in IDS]
    for c in IDS:  # una fila omitida solo se acepta como cero antes del primer caso del año
        visto = False
        for w in sems:
            r = fila(Q[ano][w], c)
            assert not (r is None and visto), ('fila omitida después del primer caso', ano, w, c)
            visto = visto or (r is not None and int(r['currentYearPastYear']) > 0)
    # el acumulado de la fuente puede bajar 1 caso de una semana a otra (reclasificaciones); se copia tal cual
out['semanal'] = semanal
out['acumulado'] = acumulado
assert [s[-1] for s in acumulado[str(SEL)]] == [r[5] for r in out['tablas']['casos']]

# ---- años completos (acumulado de la última semana de cada año) ----
COMPLETOS = [a for a in sorted(Q) if a < SEL]  # años con sus 53 semanas consultadas
PRIMERO = COMPLETOS[0]
anual = {'anos': [PRIMERO - 1] + COMPLETOS, 'casos': [], 'detenidos': [], 'detenciones': []}
for c in IDS:
    anual['casos'].append([n(fila(Q[PRIMERO][53], c), 'currentYearThisYear')] +
                          [n(fila(Q[a][53], c), 'currentYearPastYear') for a in COMPLETOS])
for clave, suf in (('detenidos', '2'), ('detenciones', '3')):
    ci = C['cierre_anual']
    for c in IDS:
        anual[clave].append([n(fila(ci['%d_%s' % (PRIMERO, suf)], c), 'currentYearThisYear')] +
                            [n(fila(ci['%d_%s' % (a, suf)], c), 'currentYearPastYear') for a in COMPLETOS])
out['anual'] = anual

# ---- mapa: hexágonos de los últimos 90 días y factores de riesgo, solo comuna de Rengo ----
NOMBRE_CAPA = {'EVE_LESIONES': 'Lesiones', 'EVE_ROB_FUVI': 'Robos', 'EVE_ROB_VI': 'Robos con violencia',
               'EVE_ROB_FU': 'Robos con fuerza', 'EVE_HURTO': 'Hurtos'}


def dentro(x, y, poli):
    ok = False
    j = len(poli) - 1
    for i in range(len(poli)):
        xi, yi = poli[i][0], poli[i][1]
        xj, yj = poli[j][0], poli[j][1]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            ok = not ok
        j = i
    return ok


if LIMITE:
    poli = json.load(open(LIMITE, encoding='utf-8'))['geometry']['coordinates'][0]
    M = C['mapa']
    capas = []
    for clave in ('EVE_LESIONES', 'EVE_ROB_FUVI', 'EVE_ROB_VI', 'EVE_ROB_FU', 'EVE_HURTO'):
        fs = M['delitos_hexagonos'][clave]['features']
        cab = fs[0]['properties']
        colores = [it['color'] for it in cab['legend']['items']]
        hexes = []
        for f in fs[1:]:
            anillo = f['geometry']['coordinates'][0]
            cx = sum(p[0] for p in anillo[:-1]) / (len(anillo) - 1)
            cy = sum(p[1] for p in anillo[:-1]) / (len(anillo) - 1)
            if not dentro(cx, cy, poli):
                continue
            p = f['properties']
            hexes.append([p['cantidad'], colores.index(p['color']), p['fecha_min'], p['fecha_max'],
                          [[round(q[1], 5), round(q[0], 5)] for q in anillo[:-1]]])
        capas.append({'id': clave, 'n': NOMBRE_CAPA[clave], 'total': sum(h[0] for h in hexes),
                      'celdas': len(hexes), 'total_area_consultada': cab['event_count'],
                      'tramos': [it['label'] for it in cab['legend']['items']], 'hex': hexes})
    factores = []
    for tipo, gj in M['factores_riesgo'].items():
        for f in gj['features']:
            p = f['properties']
            if p.get('comuna') != 'RENGO':
                continue
            factores.append({'tipo': p['ctpi_tipo'], 'desc': p['ctpi_descripcion'], 'dir': (p.get('direccion') or '').strip(),
                             'pob': (p.get('poblacion_villa') or '').strip(), 'cuad': p.get('cuadrante'),
                             'fecha': p.get('fecha_registro_terreno'), 'riesgo': (p.get('vulnerabilidades') or '').strip(),
                             'unidad': p.get('desc_destac'), 'lat': round(p['lat'], 5), 'lon': round(p['lon'], 5)})
    out['mapa'] = {'desde': M['rango'][0], 'hasta': M['rango'][1], 'lado_m': 1200, 'capas': capas,
                   'factores': sorted(factores, key=lambda f: (f['tipo'], f['desc'], f['dir'])),
                   'factores_fuera_limite': sum(1 for f in factores if not dentro(f['lon'], f['lat'], poli))}

json.dump(out, open(DST, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('ok', DST)
