#!/usr/bin/env python3
"""Descarga nocturna de datos oficiales para el portal PLADECO Rengo (v45.407 · [datos-nocturnos]).

Corre cada noche en GitHub Actions (.github/workflows/datos-externos.yml) y también a mano:

    python3 Portal_PLADECO/datos-externos/descargar.py --salida Portal_PLADECO/datos-externos/rengo.json

Fuentes (todas abiertas, sin clave, del Banco Integrado de Datos del Ministerio de Desarrollo Social y
Familia, catálogo CKAN bid-ckan.ministeriodesarrollosocial.gob.cl):
  - bip       Iniciativas de inversión del Banco Integrado de Proyectos (BIP) del año en curso, comuna 6115.
  - pobreza   Estimaciones comunales de pobreza por ingresos y multidimensional (SAE, Casen).
  - rsh       Hogares en el Registro Social de Hogares por tramo de calificación socioeconómica, último mes.
  - sivust    Índice de vulnerabilidad socioterritorial (IGVUST), último mes publicado.

Reglas: el script no calcula ni corrige cifras; copia los valores de cada fuente para Rengo y anota de qué
recurso y fecha salen. Si una fuente falla, conserva el último dato bueno (--previo) y marca el error, para que
el portal nunca quede vacío por una caída ajena. Requiere openpyxl solo para las fuentes en Excel.
"""
import argparse, csv, io, json, re, sys, time, urllib.parse, urllib.request, datetime

CKAN = 'https://bid-ckan.ministeriodesarrollosocial.gob.cl'
COMUNA = 6115  # código único territorial de Rengo
UA = {'User-Agent': 'portal-pladeco-rengo/1.0 (datos abiertos; descarga nocturna)'}
csv.field_size_limit(10**9)


def get(url, tries=3, timeout=180):
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 — se informa el error, no se oculta
            err = e
            time.sleep(5 * (i + 1))
    raise RuntimeError(f'{url}: {err}')


def ckan(action, **params):
    q = '&'.join(f'{k}={urllib.parse.quote(str(v))}' for k, v in params.items())
    d = json.loads(get(f'{CKAN}/api/3/action/{action}?{q}'))
    if not d.get('success'):
        raise RuntimeError(f'CKAN {action} sin éxito')
    return d['result']


def num(v):
    if v is None:
        return None
    s = str(v).strip()
    if s == '' or s.lower() in ('nan', 'none'):
        return None
    try:
        f = float(s)
        return int(f) if f.is_integer() else f
    except ValueError:
        return s  # p. ej. «Valores entre 1 y 9»: el dato está protegido por la fuente y se respeta tal cual


def fuente(pkg, res):
    return {
        'conjunto': pkg.get('title'),
        'url_conjunto': f"{CKAN}/dataset/{pkg.get('name')}",
        'recurso': res.get('name'),
        'url_recurso': res.get('url'),
        'actualizado_en_fuente': (res.get('last_modified') or res.get('created') or pkg.get('metadata_modified') or '')[:10],
    }


# ── BIP ──────────────────────────────────────────────────────────────────────────────────────────────
def bip():
    pkg = ckan('package_show', id='registro-de-proyectos-de-inversion')
    anio = datetime.date.today().year
    res = [r for r in pkg['resources'] if re.search(rf'\b{anio}$', r.get('name', ''))]
    if not res:  # a comienzo de año puede no estar aún: se toma el último año publicado
        anios = sorted(int(m.group(1)) for r in pkg['resources'] if (m := re.search(r'\b(20\d\d)$', r.get('name', ''))))
        anio = anios[-1]
        res = [r for r in pkg['resources'] if r.get('name', '').endswith(str(anio))]
    r = res[0]
    raw = get(r['url'], timeout=600).decode('utf-8-sig', errors='replace')
    filas = []
    for row in csv.DictReader(io.StringIO(raw, newline=''), delimiter=';'):
        if (row.get('CMN_CLAVE') or '').split('.')[0] != str(COMUNA):
            continue
        filas.append({
            'codigo': row.get('EBI_CODIGO'),
            'nombre': (row.get('EBI_NOMBRE') or '').strip(),
            'etapa': row.get('EBI_ETAPA_POSTULA'),
            'situacion': row.get('EBI_SITUACION'),
            'institucion_responsable': (row.get('EBI_INS_RESPONSABLE') or '').strip(),
            'fuente_financiamiento': (row.get('EBI_FUENTES_FINAN') or '').strip(),
            'costo_total_mm': num(row.get('EBI_COSTO_TOTAL')),
            'solicitado_anio_mm': num(row.get('EBI_SOLICITADO')),
            'asignado_vigente_mm': num(row.get('EBI_ASIGNADO_VIGENTE')),
            'gasto_vigente_mm': num(row.get('EBI_GASTO_VIGENTE')),
        })
    filas.sort(key=lambda x: -(x['costo_total_mm'] if isinstance(x['costo_total_mm'], (int, float)) else 0))
    return {'fuente': fuente(pkg, r), 'anio': anio, 'unidad_montos': 'miles de pesos (M$), según el diccionario del BIP',
            'nota': 'Iniciativas postuladas al año con comuna Rengo (CMN_CLAVE 6115). Las intercomunales sin comuna asignada no se incluyen.',
            'iniciativas': filas}


# ── Excel helpers ────────────────────────────────────────────────────────────────────────────────────
def filas_excel(contenido):
    import openpyxl  # solo para estas fuentes
    wb = openpyxl.load_workbook(io.BytesIO(contenido), read_only=True, data_only=True)
    return list(wb.worksheets[0].iter_rows(values_only=True))


def fila_rengo(filas):
    enc = None
    for i, f in enumerate(filas):
        if enc is None and f and any(isinstance(c, str) and c.strip().lower() in ('código', 'cod_com') for c in f):
            enc = [str(c).strip() if c is not None else '' for c in f]
            continue
        if enc and f and f[0] is not None and str(f[0]).split('.')[0] == str(COMUNA):
            return {enc[j]: (num(v) if not isinstance(v, str) else v.strip()) for j, v in enumerate(f) if j < len(enc) and enc[j]}
    raise RuntimeError('Rengo no aparece en la planilla')


# ── Pobreza SAE ──────────────────────────────────────────────────────────────────────────────────────
def pobreza():
    res_busq = ckan('package_search', q='pobreza comunal', rows=20, sort='metadata_modified desc')
    pkgs = [p for p in res_busq['results'] if re.match(r'base-de-datos-pobreza-comunal-\d{4}$', p['name'])]
    if not pkgs:
        raise RuntimeError('no se encontró el conjunto de pobreza comunal')
    pkg = sorted(pkgs, key=lambda p: p['name'])[-1]
    out = {'conjunto': pkg['title'], 'url_conjunto': f"{CKAN}/dataset/{pkg['name']}", 'indicadores': {}}
    for clave, patron in (('ingresos', r'ingresos'), ('multidimensional', r'multidimensional')):
        r = next((x for x in pkg['resources'] if re.search(patron, x.get('url', ''), re.I) and x.get('format', '').upper() == 'XLSX'), None)
        if not r:
            continue
        f = fila_rengo(filas_excel(get(r['url'])))
        pct = next((v for k, v in f.items() if k.lower().startswith('porcentaje')), None)
        inf = f.get('Límite inferior'); sup = f.get('Límite superior')
        out['indicadores'][clave] = {
            'fuente': fuente(pkg, r),
            'anio': int(re.search(r'(\d{4})', pkg['name']).group(1)),
            'porcentaje': pct, 'limite_inferior': inf, 'limite_superior': sup,
            'personas': next((v for k, v in f.items() if k.lower().startswith('número de personas en situación')), None),
            'poblacion_proyectada': next((v for k, v in f.items() if k.lower().startswith('número de personas según')), None),
            'tipo_estimacion': f.get('Tipo de estimación SAE (***)'),
        }
    if not out['indicadores']:
        raise RuntimeError('sin recursos de pobreza legibles')
    return out


# ── Registro Social de Hogares ───────────────────────────────────────────────────────────────────────
def rsh():
    busq = ckan('package_search', q='Hogares en RSH en zonas rurales y urbanas según CSE', rows=10, sort='metadata_modified desc')
    pkgs = [p for p in busq['results'] if p['name'].startswith('hogares-en-rsh-en-zonas-rurales-y-urbanas-segun-cse')]
    pkg = sorted(pkgs, key=lambda p: p['name'])[-1]
    r = sorted([x for x in pkg['resources'] if x.get('format', '').upper() == 'CSV'], key=lambda x: x.get('created') or '')[-1]
    raw = get(r['url'], timeout=600)
    try:
        txt = raw.decode('utf-8')
    except UnicodeDecodeError:
        txt = raw.decode('latin-1')
    rd = csv.reader(io.StringIO(txt, newline=''), delimiter=';')
    enc = [c.strip() for c in next(rd)]
    rows = [[c.strip() for c in x] for x in rd if len(x) > 3 and x[2].strip().split('.')[0] == str(COMUNA)]
    if not rows:
        raise RuntimeError('Rengo no aparece en el CSV del RSH')
    col = {c: i for i, c in enumerate(enc)}
    tramos = ['0% - 40%', '41% - 50%', '51% - 60%', '61% - 70%', '71% - 80%', '81% - 90%', '91% - 100%']
    x = rows[0]
    comuna = {t: {'total': num(x[col[f'número de hogares en tramo {t} - comuna']]),
                  'urbanos': num(x[col[f'número de hogares que residen en zonas urbanas en tramo {t} - comuna']]),
                  'rurales': num(x[col[f'número de hogares que residen en zonas rurales en tramo {t} - comuna']])} for t in tramos}
    uv = [{'unidad_vecinal': str(num(f[3])), 'tramo_0_40': num(f[col['número de hogares en tramo 0% - 40% - uv']]),
           'total': num(f[col['total - uv']])} for f in rows]
    return {'fuente': fuente(pkg, r), 'periodo': x[0],
            'total_hogares': num(x[col['total - comuna']]),
            'total_urbanos': num(x[col['total de hogares que residen en zonas urbanas - comuna']]),
            'total_rurales': num(x[col['total de hogares que residen en zonas rurales - comuna']]),
            'por_tramo': comuna, 'por_unidad_vecinal': uv,
            'nota': 'Tramos de la Calificación Socioeconómica (CSE). «Valores entre 1 y 9» es una protección de la fuente para cifras pequeñas.'}


# ── SIVUST / IGVUST ──────────────────────────────────────────────────────────────────────────────────
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']


def sivust():
    hoy = datetime.date.today()
    for k in range(0, 4):  # mes actual y hasta tres hacia atrás
        m = (hoy.month - 1 - k) % 12; a = hoy.year - (1 if hoy.month - 1 - k < 0 else 0)
        try:
            pkg = ckan('package_show', id=f'bases-de-datos-{MESES[m]}-{a}')
        except Exception:  # noqa: BLE001
            continue
        r = next((x for x in pkg['resources'] if x.get('url', '').endswith('comunal_cuartil.xlsx')), None)
        if not r:
            continue
        f = fila_rengo(filas_excel(get(r['url'])))
        return {'fuente': fuente(pkg, r), 'periodo': f'{a}{m + 1:02d}',
                'ranking_nacional': f.get('rank_nac'), 'cuartil_nacional': f.get('c_ig_nac'), 'cuartil_regional': f.get('c_ig_reg'),
                'poblacion_rsh': f.get('pob_rsh_com'), 'hogares_rsh': f.get('hog_com'), 'clasificacion': f.get('Clasificación'),
                'nota': 'IGVUST, Índice de vulnerabilidad socioterritorial. Revisar el diccionario de variables del mes para interpretar el ranking y los cuartiles.'}
    raise RuntimeError('no se encontró una base IGVUST de los últimos cuatro meses')


FUENTES = {'bip': bip, 'pobreza': pobreza, 'rsh': rsh, 'sivust': sivust}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--salida', required=True)
    ap.add_argument('--previo', help='JSON anterior: si una fuente falla se conserva su último dato bueno')
    ap.add_argument('--solo', nargs='*', choices=list(FUENTES))
    a = ap.parse_args()
    previo = {}
    if a.previo:
        try:
            previo = json.load(open(a.previo, encoding='utf-8')).get('fuentes', {})
        except Exception:  # noqa: BLE001
            previo = {}
    ahora = datetime.datetime.now(datetime.timezone.utc).astimezone(datetime.timezone(datetime.timedelta(hours=-3)))
    out = {'generado': ahora.isoformat(timespec='minutes'), 'comuna': {'codigo': COMUNA, 'nombre': 'Rengo'}, 'fuentes': {}}
    fallas = 0
    for k, fn in FUENTES.items():
        if a.solo and k not in a.solo:
            if k in previo:
                out['fuentes'][k] = previo[k]
            continue
        try:
            d = fn()
            d['estado'] = 'ok'; d['descargado'] = out['generado']
            out['fuentes'][k] = d
            print(f'ok  {k}', file=sys.stderr)
        except Exception as e:  # noqa: BLE001
            fallas += 1
            print(f'ERR {k}: {e}', file=sys.stderr)
            if k in previo:
                d = previo[k]; d['estado'] = 'dato anterior'; d['ultimo_error'] = str(e)[:300]
                out['fuentes'][k] = d
            else:
                out['fuentes'][k] = {'estado': 'error', 'ultimo_error': str(e)[:300]}
    json.dump(out, open(a.salida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return 1 if fallas == len(FUENTES) else 0


if __name__ == '__main__':
    sys.exit(main())
