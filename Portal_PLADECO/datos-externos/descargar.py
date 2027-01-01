#!/usr/bin/env python3
"""Descarga nocturna de datos oficiales para el portal PLADECO Rengo (v45.407 · [datos-nocturnos]).

Corre cada noche en GitHub Actions (.github/workflows/datos-externos.yml) y también a mano:

    python3 Portal_PLADECO/datos-externos/descargar.py --salida Portal_PLADECO/datos-externos/rengo.json

Fuentes (todas abiertas, sin clave, del Banco Integrado de Datos del Ministerio de Desarrollo Social y
Familia, catálogo CKAN bid-ckan.ministeriodesarrollosocial.gob.cl):
  - bip       Iniciativas de inversión del Banco Integrado de Proyectos (BIP), comuna 6115: año anterior, actual y siguiente.
              Se revisa solo los viernes y guarda qué cambió respecto de la revisión anterior (v45.497).
  - pobreza   Estimaciones comunales de pobreza por ingresos y multidimensional (SAE, Casen).
  - rsh       Hogares en el Registro Social de Hogares por tramo de calificación socioeconómica, último mes.
  - sivust    Índice de vulnerabilidad socioterritorial (IGVUST), último mes publicado.

v45.420 · [datos-economia] · dos fuentes más, para la ficha económica de la comuna (#ficha-comunal):
  - sii_empresas        Estadísticas de empresas por comuna del SII (planilla PUB_GEN_COMU.xlsb): empresas,
                        trabajadores dependientes y a honorarios de Rengo por año comercial, y el orden de las
                        comunas de la región por número de empresas. El SII publica una fila por género asociado al
                        RUT; el total comunal es la suma de esas filas (la hace el script y así se rotula).
  - res_constituciones  Registro de Empresas y Sociedades (datos.gob.cl): sociedades constituidas por año con
                        comuna tributaria Rengo. Se cuentan las filas de cada CSV anual completo; la API de consulta
                        del portal (datastore_search) no tiene todos los años cargados y daba cifras parciales.
                        Un año ya contado se reutiliza mientras su archivo no cambie en la fuente.

Reglas: el script no calcula ni corrige cifras; copia los valores de cada fuente para Rengo y anota de qué
recurso y fecha salen. Si una fuente falla, conserva el último dato bueno (--previo) y marca el error, para que
el portal nunca quede vacío por una caída ajena. Requiere openpyxl para las fuentes en Excel y pyxlsb para la
planilla binaria del SII.

v45.499 · [avisos-de-falla] · un archivo que llega vacío, sin sus columnas o con menos de la mitad de los registros de la
vez anterior se trata como falla: se conserva el dato bueno. Estados: «ok», «parcial» (una parte falló), «dato anterior» y
«error». El programa guarda siempre lo que obtuvo y con --avisar termina con código 1
si alguna fuente no quedó «ok», para que GitHub avise (sin esa opción, solo si fallan todas).
"""
import argparse, csv, io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, datetime

CKAN = 'https://bid-ckan.ministeriodesarrollosocial.gob.cl'
COMUNA = 6115  # código único territorial de Rengo
UA = {'User-Agent': 'datos-abiertos/1.0'}
csv.field_size_limit(10**9)


def hoy_chile():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).date()


# Límites de espera. La tarea de GitHub se corta a los 60 minutos y perdería todo lo descargado: el programa deja de pedir antes.
SILENCIO = 60          # segundos sin recibir nada
LIMITE_TOTAL = 40 * 60  # segundos para todas las fuentes juntas
INICIO = time.monotonic()
ACEPTAR_BAJAS = False  # --aceptar-bajas: una persona ya revisó la fuente y la baja grande es real
CAIDOS = set()         # servidores que ya no respondieron: se les pregunta una sola vez más por archivo


def get(url, tries=3, timeout=180):
    """Descarga url. timeout es el máximo en segundos para el archivo completo, en cada intento."""
    servidor = urllib.parse.urlsplit(url).netloc
    if servidor in CAIDOS:
        tries = 1
    err = None
    for i in range(tries):
        t0 = time.monotonic()
        if t0 - INICIO > LIMITE_TOTAL:
            raise RuntimeError(f'{url}: se agotó el tiempo total de la descarga')
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20 if servidor in CAIDOS else SILENCIO) as r:
                partes = []
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    partes.append(b)
                    if time.monotonic() - t0 > timeout or time.monotonic() - INICIO > LIMITE_TOTAL:
                        raise TimeoutError(f'la descarga superó el tiempo máximo ({timeout} s)')
                largo = r.headers.get('Content-Length')
                raw = b''.join(partes)
                if largo and len(raw) < int(largo):
                    raise RuntimeError(f'descarga incompleta ({len(raw)} de {largo} bytes)')
                CAIDOS.discard(servidor)
                return raw
        except urllib.error.HTTPError as e:
            err = e
            if e.code < 500 and e.code not in (408, 429):  # el servidor respondió que no: repetir no ayuda
                break
        except Exception as e:  # noqa: BLE001 — se informa el error, no se oculta
            err = e
        if i + 1 < tries:
            time.sleep(5 * (i + 1))
    if not isinstance(err, urllib.error.HTTPError):
        CAIDOS.add(servidor)
    raise RuntimeError(f'{url}: {err}')


def columnas(nombre, encabezado, necesarias):
    faltan = [c for c in necesarias if c not in (encabezado or [])]
    if faltan:
        raise RuntimeError(f'{nombre} cambió de formato: faltan las columnas {faltan}')


def es_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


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
# v45.497 · [proyectos-viernes] · se revisa una vez por semana, los viernes. El catálogo se consulta por la API; las
# iniciativas se leen de la planilla completa de cada año, porque el buscador de la API (datastore_search) está cargado
# a medias: el 31-12-2026 devolvía 5 de las 49 de Rengo. Si la planilla no cambió, no se vuelve a bajar.
BIP_COLUMNAS = ('CMN_CLAVE', 'EBI_CODIGO', 'EBI_NOMBRE', 'EBI_ETAPA_POSTULA', 'EBI_SITUACION', 'EBI_INS_RESPONSABLE',
                'EBI_INS_TECNICA', 'EBI_INS_FINANCIERAS', 'EBI_FUENTES_FINAN', 'EBI_COSTO_TOTAL', 'EBI_SOLICITADO', 'EBI_ASIGNADO_VIGENTE', 'EBI_GASTO_VIGENTE')
BIP_CAMPOS = (('etapa', 'etapa'), ('costo_total_mm', 'costo'), ('gasto_vigente_mm', 'gasto'))


def bip_completo(d):
    """v45.510 · ¿los datos guardados ya traen quién ejecuta y quién financia? Si no, se vuelven a leer las planillas."""
    return all('institucion_tecnica' in x for a in ((d or {}).get('anios') or {}).values() for x in a['iniciativas'])


def bip_toca(previo, hoy):
    """Toca revisar si la última revisión buena es anterior al último viernes (así un viernes fallido se recupera al día siguiente)."""
    if not bip_completo(previo):
        return True
    viernes = hoy - datetime.timedelta(days=(hoy.weekday() - 4) % 7)
    return str((previo or {}).get('revisado') or '') < viernes.isoformat()


def bip_filas(r):
    raw = get(r['url'], timeout=600)
    if r.get('size') and len(raw) < int(r['size']):
        raise RuntimeError(f'descarga incompleta de {r["name"]} ({len(raw)} de {r["size"]} bytes)')
    filas = []
    lector = csv.DictReader(io.StringIO(raw.decode('utf-8-sig', errors='replace'), newline=''), delimiter=';')
    columnas(f'la planilla del BIP «{r["name"]}»', lector.fieldnames, BIP_COLUMNAS)
    for row in lector:
        if (row.get('CMN_CLAVE') or '').split('.')[0] != str(COMUNA):
            continue
        filas.append({
            'codigo': row.get('EBI_CODIGO'),
            'nombre': (row.get('EBI_NOMBRE') or '').strip(),
            'etapa': row.get('EBI_ETAPA_POSTULA'),
            'situacion': row.get('EBI_SITUACION'),
            'institucion_responsable': (row.get('EBI_INS_RESPONSABLE') or '').strip(),
            'institucion_tecnica': (row.get('EBI_INS_TECNICA') or '').strip(),
            'instituciones_financieras': (row.get('EBI_INS_FINANCIERAS') or '').strip(),
            'fuente_financiamiento': (row.get('EBI_FUENTES_FINAN') or '').strip(),
            'costo_total_mm': num(row.get('EBI_COSTO_TOTAL')),
            'solicitado_anio_mm': num(row.get('EBI_SOLICITADO')),
            'asignado_vigente_mm': num(row.get('EBI_ASIGNADO_VIGENTE')),
            'gasto_vigente_mm': num(row.get('EBI_GASTO_VIGENTE')),
        })
    sin_costo = sum(1 for x in filas if not es_num(x['costo_total_mm']))
    if sin_costo * 2 > len(filas):
        raise RuntimeError(f'la planilla del BIP «{r["name"]}» trae {sin_costo} de {len(filas)} iniciativas sin un costo legible')
    filas.sort(key=lambda x: -(x['costo_total_mm'] if isinstance(x['costo_total_mm'], (int, float)) else 0))
    return filas


def bip_cambios(antes, ahora):
    """Compara dos revisiones. antes y ahora: {año: [iniciativas]}. Devuelve solo diferencias que están en la fuente."""
    vistos = {x['codigo'] for L in antes.values() for x in L}
    out, ya = [], set()
    for anio in sorted(ahora):
        previas = {x['codigo']: x for x in antes.get(anio, [])}
        for x in ahora[anio]:
            c = x['codigo']
            if c not in vistos:
                if c not in ya:
                    ya.add(c)
                    out.append({'tipo': 'nuevo', 'anio': int(anio), 'codigo': c, 'nombre': x['nombre']})
                continue
            for campo, tipo in BIP_CAMPOS:
                if c in previas and previas[c].get(campo) != x.get(campo):
                    out.append({'tipo': tipo, 'anio': int(anio), 'codigo': c, 'nombre': x['nombre'],
                                'antes': previas[c].get(campo), 'ahora': x.get(campo)})
        actuales = {x['codigo'] for x in ahora[anio]}
        out += [{'tipo': 'sale', 'anio': int(anio), 'codigo': c, 'nombre': x['nombre']} for c, x in previas.items() if c not in actuales]
    return out


def bip():
    pkg = ckan('package_show', id='registro-de-proyectos-de-inversion')
    previo = PREVIO.get('bip') or {}
    hoy = hoy_chile()
    res = {}
    for r in pkg['resources']:
        m = re.search(r'\b(20\d\d)$', r.get('name', ''))
        if m and hoy.year - 1 <= int(m.group(1)) <= hoy.year + 1:
            res[m.group(1)] = r
    if not res:
        raise RuntimeError('el catálogo del BIP no trae planillas de los años recientes')
    perdidos = [a for a in (previo.get('anios') or {}) if a not in res and int(a) >= hoy.year - 1]
    if perdidos:
        raise RuntimeError(f'el catálogo del BIP ya no trae la planilla de {", ".join(perdidos)}')
    anios = {}
    for a, r in sorted(res.items()):
        mod = r.get('last_modified') or r.get('created') or ''
        p = (previo.get('anios') or {}).get(a)
        if p and mod and p.get('version') == mod and bip_completo({'anios': {a: p}}):
            anios[a] = p
        else:
            anios[a] = {'version': mod, 'fuente': fuente(pkg, r), 'iniciativas': bip_filas(r)}
            antes, ahora = len((p or {}).get('iniciativas') or []), len(anios[a]['iniciativas'])
            if antes and not ACEPTAR_BAJAS and (not ahora or (antes >= 10 and ahora * 2 < antes)):
                raise RuntimeError(f'la planilla del BIP {a} trae {ahora} iniciativas de Rengo y antes traía {antes}: se conserva la anterior hasta revisarla')
    # año que se muestra primero: el más nuevo que ya tenga al menos la mitad de las iniciativas del anterior. En enero la
    # planilla del año nuevo recién comienza a llenarse (el 31-12-2026 la de 2027 tenía una).
    orden = sorted(anios)
    anio = orden[0]
    for a in orden[1:]:
        if anios[a]['iniciativas'] and len(anios[a]['iniciativas']) * 2 >= len(anios[anio]['iniciativas']):
            anio = a
    if not anios[anio]['iniciativas']:
        raise RuntimeError('la planilla del BIP no trae iniciativas de Rengo')
    historial = list(previo.get('cambios') or [])
    if previo.get('anios'):
        dif = bip_cambios({a: x['iniciativas'] for a, x in previo['anios'].items()}, {a: x['iniciativas'] for a, x in anios.items()})
        if dif:
            historial = [{'fecha': hoy.isoformat(), 'cambios': dif}] + [h for h in historial if h.get('fecha') != hoy.isoformat()]
    corte = re.search(r'al (\d\d)-(\d\d)-(\d{4})', pkg.get('title') or '')
    return {'fuente': anios[anio]['fuente'], 'anio': int(anio), 'unidad_montos': 'miles de pesos (M$), según el diccionario del BIP',
            'nota': 'Iniciativas postuladas al año con comuna Rengo (CMN_CLAVE 6115). Las intercomunales sin comuna asignada no se incluyen.',
            'revisado': hoy.isoformat(), 'corte': '-'.join(corte.groups()[::-1]) if corte else None,
            'iniciativas': anios[anio]['iniciativas'], 'anios': anios, 'cambios': historial[:52]}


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
    for clave in set(out['indicadores']) | set((PREVIO.get('pobreza') or {}).get('indicadores') or {}):
        if not es_num((out['indicadores'].get(clave) or {}).get('porcentaje')):
            raise RuntimeError(f'la planilla de pobreza cambió de formato: falta el porcentaje de pobreza ({clave})')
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
    columnas('el archivo del RSH', enc, ['total - comuna', 'total - uv'] + [f'número de hogares en tramo {t} - comuna' for t in tramos])
    x = rows[0]
    if not es_num(num(x[col['total - comuna']])):
        raise RuntimeError('el archivo del RSH no trae el total de hogares de Rengo')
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
        r = next((x for x in pkg['resources'] if re.search(r'igvust_comunal(_cuartil)?\.xlsx$', x.get('url', ''), re.I)), None)
        if not r:
            continue
        # si el mes más nuevo no se puede leer, no se retrocede: se conserva el último dato bueno
        periodo = f'{a}{m + 1:02d}'
        antes = str((PREVIO.get('sivust') or {}).get('periodo') or '')
        if antes > periodo:
            raise RuntimeError(f'la planilla más nueva que se pudo leer es de {periodo}; se conserva la de {antes}')
        f = fila_rengo(filas_excel(get(r['url'])))
        # v45.496: hasta octubre de 2026 la fuente publicaba cuartiles (c_ig_*); desde noviembre, quintiles (qn_ig y qr_ig)
        if f.get('qn_ig') is not None:
            grupos = {'escala': 'quintil', 'grupos': 5, 'grupo_nacional': f.get('qn_ig'), 'grupo_regional': f.get('qr_ig')}
        else:
            grupos = {'escala': 'cuartil', 'grupos': 4, 'grupo_nacional': f.get('c_ig_nac'), 'grupo_regional': f.get('c_ig_reg')}
        if f.get('rank_nac') is None or grupos['grupo_nacional'] is None:
            raise RuntimeError('la planilla IGVUST cambió de formato: faltan el lugar o el grupo de Rengo')
        return {'fuente': fuente(pkg, r), 'periodo': periodo, 'ranking_nacional': f.get('rank_nac'), **grupos,
                'poblacion_rsh': f.get('pob_rsh_com', f.get('pobrsh_com')), 'hogares_rsh': f.get('hog_com'),
                'clasificacion': f.get('Clasificación', f.get('tipo_com')),
                'nota': 'IGVUST, Índice de vulnerabilidad socioterritorial. El lugar 1 y el grupo 1 corresponden a la mayor vulnerabilidad.'}
    raise RuntimeError('no se encontró una base IGVUST de los últimos cuatro meses')


# ── v45.420 · SII: empresas por comuna ───────────────────────────────────────────────────────────────
SII_PAGINA = 'https://www.sii.cl/sobre_el_sii/estadisticas_de_empresas.html'
SII_URL = 'https://www.sii.cl/sobre_el_sii/empresas/PUB_GEN_COMU.xlsb'
SII_CAMPOS = {
    'empresas': 'Número de empresas',
    'trabajadores_dependientes': 'Número de trabajadores dependientes informados',
    'trabajadores_honorarios': 'Número de trabajadores a honorarios informados',
    'ventas_uf': 'Ventas anuales en UF',
}
PREVIO = {}  # lo llena main(): último JSON bueno, para no volver a contar años que no cambiaron


def modificado(url):
    """Fecha Last-Modified de un archivo (AAAA-MM-DD), o '' si el servidor no la informa."""
    try:
        req = urllib.request.Request(url, headers=UA, method='HEAD')
        with urllib.request.urlopen(req, timeout=60) as r:
            lm = r.headers.get('Last-Modified')
        return datetime.datetime.strptime(lm, '%a, %d %b %Y %H:%M:%S GMT').date().isoformat() if lm else ''
    except Exception:  # noqa: BLE001
        return ''


def sii_empresas():
    import tempfile
    from pyxlsb import open_workbook  # solo para esta fuente
    contenido = get(SII_URL, timeout=600)
    with tempfile.NamedTemporaryFile(suffix='.xlsb', delete=False) as t:
        t.write(contenido)
        ruta = t.name
    try:
        with open_workbook(ruta) as wb:
            filas = [[c.v for c in r] for r in wb.get_sheet('Datos').rows()]
    finally:
        os.unlink(ruta)
    i_enc = next((i for i, f in enumerate(filas) if f and isinstance(f[0], str) and f[0].strip() == 'Año Comercial'), None)
    if i_enc is None:
        raise RuntimeError('la planilla del SII cambió de formato: no se encontró el encabezado «Año Comercial»')
    enc = [str(c).strip() if c is not None else '' for c in filas[i_enc]]
    col = {c: i for i, c in enumerate(enc)}
    faltan = [v for v in list(SII_CAMPOS.values()) + ['Comuna del domicilio o casa matriz', 'Región del domicilio o casa matriz'] if v not in col]
    if faltan:
        raise RuntimeError(f'la planilla del SII no trae las columnas {faltan}')
    c_com, c_reg = col['Comuna del domicilio o casa matriz'], col['Región del domicilio o casa matriz']
    tot = {}  # (año, comuna) -> {campo: suma | 'protegido'}
    for f in filas[i_enc + 1:]:
        if not f or not isinstance(f[0], (int, float)):
            continue
        if not str(f[c_reg] or '').startswith('Región del Libertador'):
            continue
        k = (int(f[0]), str(f[c_com]).strip())
        a = tot.setdefault(k, {c: 0 for c in SII_CAMPOS})
        for campo, nombre in SII_CAMPOS.items():
            v = f[col[nombre]]
            if a[campo] == 'protegido':
                continue
            if isinstance(v, (int, float)):
                a[campo] += v
            else:  # «*»: el SII protege cifras de pocas empresas; el total queda sin calcular
                a[campo] = 'protegido'
    serie = []
    for (anio, comuna), a in sorted(tot.items()):
        if comuna.lower() != 'rengo':
            continue
        serie.append({'anio_comercial': anio, **{c: (int(v) if c != 'ventas_uf' and isinstance(v, float) else (round(v) if isinstance(v, float) else v)) for c, v in a.items()}})
    if not serie:
        raise RuntimeError('Rengo no aparece en la planilla del SII')
    ultimo = serie[-1]['anio_comercial']
    antes = {x['anio_comercial']: x.get('empresas') for x in (PREVIO.get('sii_empresas') or {}).get('serie', [])}
    if antes and ultimo < max(antes):
        raise RuntimeError(f'la planilla del SII llega hasta {ultimo} y antes llegaba hasta {max(antes)}')
    if not es_num(serie[-1]['empresas']) or not ACEPTAR_BAJAS and serie[-1]['empresas'] * 2 < (antes.get(max(antes)) if antes and es_num(antes.get(max(antes))) else 0):
        raise RuntimeError(f'la planilla del SII trae {serie[-1]["empresas"]} empresas en {ultimo}: se conserva el dato anterior hasta revisarla')
    region = sorted(((a['empresas'], c) for (y, c), a in tot.items() if y == ultimo and isinstance(a['empresas'], (int, float)) and c != 'Sin Información'), reverse=True)
    lugar = next((i + 1 for i, (_, c) in enumerate(region) if c.lower() == 'rengo'), None)
    return {
        'fuente': {'conjunto': 'Estadísticas de empresas por comuna (SII)', 'url_conjunto': SII_PAGINA,
                   'recurso': 'PUB_GEN_COMU.xlsb', 'url_recurso': SII_URL, 'actualizado_en_fuente': modificado(SII_URL)},
        'serie': serie,
        'ranking_regional': {'anio_comercial': ultimo, 'lugar': lugar, 'comunas': len(region),
                             'primeras': [{'comuna': c, 'empresas': int(v)} for v, c in region[:6]]},
        'nota': 'Totales de Rengo sumando las filas por género asociado al RUT (cálculo del script). El orden regional también lo hace el script con la misma planilla. Año comercial: el año de la actividad informada, no el año tributario. El SII advierte que estas cifras cambian con rectificaciones y fiscalización.',
    }


# ── v45.420 · Registro de Empresas y Sociedades (datos.gob.cl) ──────────────────────────────────────
DATOS = 'https://datos.gob.cl'
RES_PKG = 'registro-de-empresas-y-sociedades'


def res_constituciones():
    d = json.loads(get(f'{DATOS}/api/3/action/package_show?id={RES_PKG}'), strict=False)
    if not d.get('success'):
        raise RuntimeError('datos.gob.cl: package_show sin éxito')
    pkg = d['result']
    antes = {x.get('anio'): x for x in (PREVIO.get('res_constituciones') or {}).get('por_anio', [])}
    por_anio, errores, bien = [], [], 0
    for r in pkg['resources']:
        m = re.search(r'(20\d\d)', r.get('name', ''))
        if not m or (r.get('format') or '').lower() != 'csv':
            continue
        anio = int(m.group(1))
        mod = (r.get('last_modified') or r.get('created') or '')[:10]
        corte = re.search(r'corte al (.+)$', r.get('name', ''))
        p = antes.get(anio)
        if p and p.get('actualizado_en_fuente') == mod and isinstance(p.get('constituciones'), int):
            por_anio.append(p)
            bien += 1
            continue
        try:
            raw = get(r['url'], timeout=600)
            if r.get('size') and len(raw) < int(r['size']):
                raise RuntimeError(f'descarga incompleta ({len(raw)} de {r["size"]} bytes)')
            txt = raw.decode('utf-8-sig', errors='replace')
            n, tipos = 0, {}
            lector = csv.DictReader(io.StringIO(txt, newline=''), delimiter=';')
            columnas('el archivo', lector.fieldnames, ('Comuna Tributaria', 'Tipo de actuacion', 'Codigo de sociedad'))
            for row in lector:
                if (row.get('Comuna Tributaria') or '').strip().upper() != 'RENGO':
                    continue
                if 'CONSTITU' not in (row.get('Tipo de actuacion') or '').upper():
                    continue
                n += 1
                t = (row.get('Codigo de sociedad') or 'Sin dato').strip()
                tipos[t] = tipos.get(t, 0) + 1
            if p and not ACEPTAR_BAJAS and es_num(p.get('constituciones')) and p['constituciones'] >= 10 and n * 2 < p['constituciones']:
                raise RuntimeError(f'trae {n} sociedades y antes traía {p["constituciones"]}')
            por_anio.append({'anio': anio, 'constituciones': n, 'por_tipo': dict(sorted(tipos.items(), key=lambda x: -x[1])),
                             'corte': corte.group(1).strip() if corte else None, 'recurso': r.get('name'),
                             'url_recurso': r.get('url'), 'actualizado_en_fuente': mod})
            bien += 1
        except Exception as e:  # noqa: BLE001 — un año que falla no borra los demás
            errores.append(f'{anio}: {e}')
            if p:
                por_anio.append(p)
    if not bien:
        raise RuntimeError('; '.join(errores) or 'sin recursos CSV')
    perdidos = sorted(set(antes) - {x['anio'] for x in por_anio})
    if perdidos:  # el catálogo dejó de traer años que ya estaban contados: se conservan
        errores.append(f'el catálogo ya no trae {", ".join(map(str, perdidos))}')
        por_anio += [antes[x] for x in perdidos]
    por_anio.sort(key=lambda x: x['anio'])
    out = {'fuente': {'conjunto': pkg.get('title'), 'url_conjunto': f'{DATOS}/dataset/{RES_PKG}',
                      'recurso': por_anio[-1].get('recurso'), 'url_recurso': por_anio[-1].get('url_recurso'),
                      'actualizado_en_fuente': max(x.get('actualizado_en_fuente') or '' for x in por_anio)},
           'por_anio': por_anio,
           'nota': 'Sociedades constituidas en el Registro de Empresas y Sociedades (Ley 20.659, «empresa en un día») con comuna tributaria Rengo. No incluye las sociedades constituidas por escritura pública fuera del registro.'}
    if errores:
        out['errores_parciales'] = errores
    return out


FUENTES = {'bip': bip, 'pobreza': pobreza, 'rsh': rsh, 'sivust': sivust,
           'sii_empresas': sii_empresas, 'res_constituciones': res_constituciones}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--salida', required=True)
    ap.add_argument('--previo', help='JSON anterior: si una fuente falla se conserva su último dato bueno')
    ap.add_argument('--solo', nargs='*', choices=list(FUENTES))
    ap.add_argument('--aceptar-bajas', action='store_true', help='acepta una baja de más de la mitad de los registros, ya revisada en la fuente')
    ap.add_argument('--avisar', action='store_true', help='termina con código 1 si falla cualquier fuente (la tarea debe guardar los datos igual)')
    a = ap.parse_args()
    global ACEPTAR_BAJAS
    ACEPTAR_BAJAS = a.aceptar_bajas
    previo = {}
    if a.previo:
        try:
            previo = json.load(open(a.previo, encoding='utf-8')).get('fuentes', {})
        except Exception:  # noqa: BLE001
            previo = {}
    PREVIO.update(previo)
    ahora = datetime.datetime.now(datetime.timezone.utc).astimezone(datetime.timezone(datetime.timedelta(hours=-3)))
    out = {'generado': ahora.isoformat(timespec='minutes'), 'comuna': {'codigo': COMUNA, 'nombre': 'Rengo'}, 'fuentes': {}}
    fallas = []
    for k, fn in FUENTES.items():
        if a.solo and k not in a.solo:
            if k in previo:
                out['fuentes'][k] = previo[k]
            continue
        if k == 'bip' and not a.solo and k in previo and not bip_toca(previo[k], hoy_chile()):
            out['fuentes'][k] = previo[k]
            print('--  bip: se revisa los viernes', file=sys.stderr)
            continue
        try:
            d = fn()
            d['estado'] = 'parcial' if d.get('errores_parciales') else 'ok'; d['descargado'] = out['generado']
            out['fuentes'][k] = d
            if d['estado'] == 'ok':
                print(f'ok  {k}', file=sys.stderr)
            else:
                fallas.append((k, 'parcial: ' + '; '.join(d['errores_parciales'])))
                print(f'ERR {k}: {fallas[-1][1]}', file=sys.stderr)
        except Exception as e:  # noqa: BLE001
            fallas.append((k, str(e)))
            print(f'ERR {k}: {e}', file=sys.stderr)
            if k in previo:
                d = previo[k]; d['estado'] = 'dato anterior'; d['ultimo_error'] = str(e)[:300]
                out['fuentes'][k] = d
            else:
                out['fuentes'][k] = {'estado': 'error', 'ultimo_error': str(e)[:300]}
    with open(a.salida + '.tmp', 'w', encoding='utf-8') as f:  # se reemplaza de una vez: un corte no deja el archivo a medias
        json.dump(out, f, ensure_ascii=False, indent=1)
    os.replace(a.salida + '.tmp', a.salida)
    if fallas:
        print(f'\n{len(fallas)} de {len(FUENTES)} fuentes fallaron. Se guardó el resto y se conservó el dato anterior:', file=sys.stderr)
        for k, e in fallas:
            if os.environ.get('GITHUB_ACTIONS'):  # aparece como aviso en la página de la ejecución
                print(f'::error title=Falló {k}::' + e[:400].replace('%', '%25').replace('\n', ' '))
            else:
                print(f'  {k}: {e[:400]}', file=sys.stderr)
    return 1 if (fallas if a.avisar else len(fallas) == len(FUENTES)) else 0


if __name__ == '__main__':
    sys.exit(main())
