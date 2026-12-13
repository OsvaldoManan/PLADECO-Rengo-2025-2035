#!/usr/bin/env python3
"""Arma Portal_PLADECO/clima-diagnostico.json (v45.432 · [clima]).

    python3 Portal_PLADECO/datos-externos/clima/construir.py \
        Portal_PLADECO/datos-externos/clima/era5-crudo-2026-12-13.json \
        Portal_PLADECO/clima-rengo.json Portal_PLADECO/clima-diagnostico.json \
        Portal_PLADECO/datos-externos/clima/conaf-ficha-06115-2026-12-13.json \
        Portal_PLADECO/datos-abiertos/clima

Entrada: serie diaria del reanálisis ERA5 (Copernicus/ECMWF) servida por Open-Meteo para la celda que contiene
el valle de Rengo. Para repetir la descarga (sin clave):
  https://archive-api.open-meteo.com/v1/archive?latitude=-34.4064&longitude=-70.8583&start_date=1981-01-01
  &end_date=AAAA-MM-DD&daily=temperature_2m_max,temperature_2m_min,temperature_2m_mean,precipitation_sum,
  sunshine_duration,shortwave_radiation_sum,et0_fao_evapotranspiration&timezone=America/Santiago&models=era5
Importante: pedir siempre models=era5. Sin ese parámetro Open-Meteo mezcla ERA5 con otro modelo desde 2017 y
la serie salta (las heladas caen de ~25 a ~1 por año), lo que inventaría una tendencia.

El cuarto archivo es la ficha de Rengo del Visor Comunal de CONAF
(https://evaluacion-prioritaria.conaf.cl/capas/fichas/06115.json), de donde se copian los incendios por temporada.

Todo lo demás que sale de aquí es cálculo propio sobre esa serie: promedios, conteos de días, tendencias (pendiente de
Sen y prueba de Mann-Kendall) y olas de calor. No se corrige ni se ajusta ningún valor de la fuente.
"""
import json, math, sys, collections, statistics as st

SRC, EST, DST = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(SRC, encoding='utf-8'))
D = d['daily']
N = len(D['time'])
REF = (1991, 2020)   # normal climatológica vigente de la OMM
BASE = (1981, 2010)  # periodo base para el umbral de olas de calor


def r1(x): return round(x, 1)
def r2(x): return round(x, 2)


dias = [{'f': D['time'][i], 'y': int(D['time'][i][:4]), 'm': int(D['time'][i][5:7]),
         'tx': D['temperature_2m_max'][i], 'tn': D['temperature_2m_min'][i], 'tm': D['temperature_2m_mean'][i],
         'pp': D['precipitation_sum'][i], 'rad': D['shortwave_radiation_sum'][i],
         'et0': D['et0_fao_evapotranspiration'][i]} for i in range(N)]
assert all(v is not None for x in dias for v in x.values())

# umbral de ola de calor: percentil 90 de la máxima diaria de cada mes en el periodo base
def pct(v, p):
    v = sorted(v); k = (len(v) - 1) * p; f = math.floor(k); c = min(f + 1, len(v) - 1)
    return v[f] + (v[c] - v[f]) * (k - f)
P90 = {m: pct([x['tx'] for x in dias if x['m'] == m and BASE[0] <= x['y'] <= BASE[1]], .9) for m in range(1, 13)}

por_ano = collections.defaultdict(list)
for x in dias: por_ano[x['y']].append(x)
ULT = max(por_ano)
completos = [y for y in sorted(por_ano) if len(por_ano[y]) >= 365]
parcial = None if ULT in completos else ULT


def olas(lst):
    """Eventos de 3 o más días seguidos con máxima sobre el percentil 90 del mes (criterio DMC), noviembre a marzo."""
    n = racha = 0
    for x in lst:
        if x['m'] in (11, 12, 1, 2, 3) and x['tx'] > P90[x['m']]:
            racha += 1
        else:
            n += racha >= 3; racha = 0
    return n + (racha >= 3)


def resumen(lst):
    pp = sum(x['pp'] for x in lst)
    return {'tx': r2(st.mean(x['tx'] for x in lst)), 'tn': r2(st.mean(x['tn'] for x in lst)),
            'tm': r2(st.mean(x['tm'] for x in lst)), 'pp': r1(pp),
            'd30': sum(1 for x in lst if x['tx'] >= 30), 'hel': sum(1 for x in lst if x['tn'] <= 0),
            'dll': sum(1 for x in lst if x['pp'] >= 1), 'd20': sum(1 for x in lst if x['pp'] >= 20),
            'pmax': r1(max(x['pp'] for x in lst)), 'txx': r1(max(x['tx'] for x in lst)),
            'tnn': r1(min(x['tn'] for x in lst)), 'olas': olas(lst),
            'rad': r2(st.mean(x['rad'] for x in lst) / 3.6),  # MJ/m² día → kWh/m² día
            'et0': r1(sum(x['et0'] for x in lst)), 'bal': r1(pp - sum(x['et0'] for x in lst))}


A = {y: resumen(por_ano[y]) for y in completos}
ref_pp = st.mean(A[y]['pp'] for y in range(REF[0], REF[1] + 1))
for y in A: A[y]['pp_pct'] = round(A[y]['pp'] / ref_pp * 100)

CAMPOS = ['tx', 'tn', 'tm', 'pp', 'pp_pct', 'd30', 'hel', 'dll', 'd20', 'pmax', 'txx', 'tnn', 'olas', 'rad', 'et0', 'bal']
out = {
    'id': 'dcd-clima-diag', 'comuna': 'Rengo', 'generado': '2026-12-13',
    'celda': {'lat': d['latitude'], 'lon': d['longitude'], 'altura_m': d['elevation'], 'resolucion': '0,25° (unos 25 km)'},
    'periodo': [completos[0], completos[-1]], 'ref': list(REF), 'base_olas': list(BASE),
    'campos': CAMPOS, 'anos': completos, 'anual': [[A[y][c] for c in CAMPOS] for y in completos],
    'ref_pp_mm': r1(ref_pp),
}
if parcial:
    lst = por_ano[parcial]
    out['parcial'] = {'ano': parcial, 'hasta': lst[-1]['f'], 'dias': len(lst), 'pp': r1(sum(x['pp'] for x in lst)),
                      'd30': sum(1 for x in lst if x['tx'] >= 30), 'hel': sum(1 for x in lst if x['tn'] <= 0)}

# promedios por periodo
PER = [(1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020), (2021, completos[-1])]
out['periodos'] = [{'de': a, 'a': b, **{c: r2(st.mean(A[y][c] for y in range(a, b + 1))) for c in ('tx', 'tn', 'tm', 'pp', 'd30', 'hel', 'dll', 'd20', 'olas', 'rad', 'et0', 'bal')}} for a, b in PER]
out['normal'] = {c: r2(st.mean(A[y][c] for y in range(REF[0], REF[1] + 1))) for c in ('tx', 'tn', 'tm', 'pp', 'd30', 'hel', 'dll', 'rad', 'et0', 'bal')}


# tendencias: pendiente de Sen y prueba de Mann-Kendall (dos colas, con corrección por empates)
def mann_kendall(v):
    n = len(v); s = 0; pend = []
    for i in range(n - 1):
        for j in range(i + 1, n):
            s += (v[j] > v[i]) - (v[j] < v[i]); pend.append((v[j] - v[i]) / (j - i))
    emp = collections.Counter(v)
    var = (n * (n - 1) * (2 * n + 5) - sum(t * (t - 1) * (2 * t + 5) for t in emp.values())) / 18
    z = 0 if s == 0 else (s - (1 if s > 0 else -1)) / math.sqrt(var)
    p = math.erfc(abs(z) / math.sqrt(2))
    return st.median(pend), p


out['tendencias'] = {}
for c in ('tx', 'tn', 'tm', 'pp', 'd30', 'hel', 'dll', 'olas', 'rad', 'et0', 'bal'):
    sen, p = mann_kendall([A[y][c] for y in completos])
    out['tendencias'][c] = {'por_decada': round(sen * 10, 2), 'p': round(p, 4), 'significativa': p < 0.05}

# clima de cada mes en la normal de referencia
mes = collections.defaultdict(lambda: collections.defaultdict(list))
for x in dias:
    if REF[0] <= x['y'] <= REF[1]: mes[x['m']][x['y']].append(x)
out['mensual'] = [{'m': m, 'pp': r1(st.mean(sum(x['pp'] for x in l) for l in mes[m].values())),
                   'tx': r1(st.mean(st.mean(x['tx'] for x in l) for l in mes[m].values())),
                   'tn': r1(st.mean(st.mean(x['tn'] for x in l) for l in mes[m].values())),
                   'rad': r2(st.mean(st.mean(x['rad'] for x in l) for l in mes[m].values()) / 3.6)} for m in range(1, 13)]
out['pct_lluvia_may_ago'] = round(sum(x['pp'] for x in out['mensual'][4:8]) / sum(x['pp'] for x in out['mensual']) * 100)

# extremos diarios del periodo completo
out['extremos'] = {
    'lluvia': [[x['f'], x['pp']] for x in sorted(dias, key=lambda x: -x['pp'])[:8]],
    'calor': [[x['f'], x['tx']] for x in sorted(dias, key=lambda x: -x['tx'])[:8]],
    'frio': [[x['f'], x['tn']] for x in sorted(dias, key=lambda x: x['tn'])[:8]]}
out['p90_olas'] = {str(m): r1(P90[m]) for m in (11, 12, 1, 2, 3)}

# rachas de años bajo la normal de lluvia
bajo = [y for y in completos if A[y]['pp'] < ref_pp]
out['anos_bajo_normal_2010_2022'] = sum(1 for y in range(2010, 2023) if A[y]['pp'] < ref_pp)

# contraste con la estación DGA Rengo (años válidos del Explorador Climático CR2)
est = [(e[0], e[1]) for e in json.load(open(EST, encoding='utf-8'))['precipitacion']['serie'] if e[1] is not None and e[0] in A]
xs = [e[1] for e in est]; ys = [A[e[0]]['pp'] for e in est]
mx, my = st.mean(xs), st.mean(ys)
r = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
out['contraste_estacion'] = {'anos': len(est), 'de': est[0][0], 'a': est[-1][0], 'estacion_mm': round(mx), 'era5_mm': round(my), 'r': r2(r),
                             'razon': r2(my / mx)}
# incendios forestales: ficha de Rengo del Visor Comunal de CONAF (se copia tal cual; no se calcula nada salvo ubicar la peor temporada)
if len(sys.argv) > 4:
    F = json.load(open(sys.argv[4], encoding='utf-8'))
    I = F['incendios']
    serie = [[t['temporada'], t['n'], t['superficie_ha']] for t in I['serie_larga'] if not (t['n'] == 0 and t['temporada'] > I['quinquenio']['fin'])]
    peor = max(serie, key=lambda t: t[2])
    out['incendios'] = {'serie': serie, 'quinquenio': I['quinquenio'], 'peor': peor,
                        'meses': [[m['mes'], m['n']] for m in sorted(I['por_mes'], key=lambda m: -m['n'])[:3]],
                        'riesgo': {'pct_alto': F['riesgo']['pct_alto_muyalto'], 'ha_alto': F['riesgo']['ha_alto_muyalto'], 'ha_evaluadas': F['riesgo']['ha_evaluadas']},
                        'causa_principal': [I['causas'][0]['causa'], I['causas'][0]['n'], I['causas'][0]['pct']]}
# archivos CSV para el catálogo de datos abiertos, uno por tipo de diagnóstico (quinto argumento: carpeta de salida)
if len(sys.argv) > 5:
    import csv, os
    os.makedirs(sys.argv[5], exist_ok=True)
    def guardar(nombre, cab, filas):
        with open(os.path.join(sys.argv[5], nombre), 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f); w.writerow(cab); w.writerows(filas)
    guardar('clima-temperatura-anual.csv',
            ['ano', 'temp_maxima_media_c', 'temp_minima_media_c', 'temp_media_c', 'dias_sobre_30c', 'heladas', 'olas_de_calor', 'maxima_mas_alta_c', 'minima_mas_baja_c'],
            [[y] + [A[y][c] for c in ('tx', 'tn', 'tm', 'd30', 'hel', 'olas', 'txx', 'tnn')] for y in completos])
    guardar('clima-lluvia-anual.csv',
            ['ano', 'lluvia_mm', 'lluvia_pct_del_promedio_1991_2020', 'dias_con_lluvia', 'dias_con_20mm_o_mas', 'dia_mas_lluvioso_mm', 'evapotranspiracion_referencia_mm', 'balance_lluvia_menos_evapotranspiracion_mm'],
            [[y] + [A[y][c] for c in ('pp', 'pp_pct', 'dll', 'd20', 'pmax', 'et0', 'bal')] for y in completos])
    guardar('clima-sol-anual.csv', ['ano', 'radiacion_solar_kwh_m2_dia'], [[y, A[y]['rad']] for y in completos])
    guardar('clima-mensual-1991-2020.csv', ['mes', 'lluvia_mm', 'temp_maxima_c', 'temp_minima_c', 'radiacion_solar_kwh_m2_dia'],
            [[m['m'], m['pp'], m['tx'], m['tn'], m['rad']] for m in out['mensual']])
    guardar('clima-dias-extremos.csv', ['tipo', 'puesto', 'fecha', 'valor', 'unidad'],
            [[t, i + 1, f, v, u] for t, k, u in (('dia_mas_lluvioso', 'lluvia', 'mm'), ('dia_mas_caluroso', 'calor', 'C'), ('noche_mas_fria', 'frio', 'C')) for i, (f, v) in enumerate(out['extremos'][k])])
    if 'incendios' in out:
        guardar('incendios-forestales-temporada.csv', ['temporada', 'incendios', 'superficie_afectada_ha'], out['incendios']['serie'])
json.dump(out, open(DST, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('ok', DST)
