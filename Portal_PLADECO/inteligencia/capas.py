# -*- coding: utf-8 -*-
"""Exporta los 58 mapas de la maqueta 3D para verlos en 2D. Usa las mismas funciones que arman la maqueta (07_Maqueta_3D/scripts/mapas.py),
así que cada zona, color, nombre y cifra es idéntico en 2D y en 3D. Escribe inteligencia/capas/<clave>.json (y .png o .webp si es una imagen).
Uso: python3 capas.py && python3 atlas.py"""
import sys, os, json, math, base64, shutil
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(A); O = A+'/capas'
sys.path.insert(0, P+'/07_Maqueta_3D/scripts')
import mapas as MT
W, E, S, N = -70.965, -70.462, -34.613, -34.274
lim = [np.array(p[0]) for p in json.load(open(P+'/06_Mapa_3D/datos/limite_comunal_rengo.geojson'))['features'][0]['geometry']['coordinates']]
def partes(ge):
    t, c = ge['type'], ge['coordinates']
    return [c] if t == 'LineString' else c if t == 'Polygon' else [r for p in c for r in p] if t == 'MultiPolygon' else []
def dentro(x, y):
    r = lim[0]; x1, y1 = r[:-1].T; x2, y2 = r[1:].T
    with np.errstate(all='ignore'): return bool((((y1 > y) != (y2 > y)) & (x < (x2-x1)*(y-y1)/(y2-y1)+x1)).sum() % 2)
def mascara(lo, la):
    m = np.zeros((len(la), len(lo)), bool); r = lim[0]; x1, y1 = r[:-1].T; x2, y2 = r[1:].T
    for i, y in enumerate(la):
        k = (y1 > y) != (y2 > y)
        if k.any(): m[i] = (lo[:, None] < ((x2-x1)[k]*(y-y1[k])/(y2-y1)[k]+x1[k])).sum(1) % 2 > 0
    return m
KX, KY = 111320*math.cos(math.radians((S+N)/2)), 110922
def dp(p, t):
    if len(p) < 3 or t <= 0: return p
    k = np.zeros(len(p), bool); k[0] = k[-1] = True; st = [(0, len(p)-1)]; Z = p*np.array([KX, KY])
    while st:
        a, b = st.pop()
        if b-a < 2: continue
        d = Z[b]-Z[a]; L = math.hypot(*d); w = Z[a+1:b]-Z[a]; s = np.abs(d[0]*w[:, 1]-d[1]*w[:, 0])/L if L > 1e-6 else np.hypot(w[:, 0], w[:, 1]); i = int(s.argmax())
        if s[i] > t: i += a+1; k[i] = True; st += [(a, i), (i, b)]
    return p[k]
def enc(r, t):
    q = np.round(dp(np.array([[x[0], x[1]] for x in r], float), t), 5); q = q[np.r_[True, (np.diff(q, axis=0) != 0).any(1)]]
    return None if len(q) < 2 else [float(x) for x in q.ravel()]
def toca(r):
    a = np.array([x[:2] for x in r]); return not (a[:, 0].max() < W or a[:, 0].min() > E or a[:, 1].max() < S or a[:, 1].min() > N)
R = MT.mapas(dict(u=lambda x: x, v=lambda y: y, enc=enc, dentro=dentro, partes=partes, toca=toca, mascara=mascara))
shutil.rmtree(O, ignore_errors=True); os.makedirs(O)
W_ = lambda n, d: open(O+'/'+n, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':'), default=float))
W_('manzanas.json', R['z'])
for m in R['m']:
    o = {k: m[k] for k in ('po', 'li', 'pt', 'p3', 'q3', 'zc', 'c', 'lg', 'y', 'yn', 'yt', 's', 'cy', 'x') if m.get(k)}
    for k, e in (('r', 'png'), ('im', 'webp')):
        if m.get(k): open('%s/%s.%s' % (O, m['k'], e), 'wb').write(base64.b64decode(m[k]['p'])); o[k] = {'f': m['k']+'.'+e, 'b': m[k]['b'], 'e': m[k].get('e')}
    W_(m['k']+'.json', o)
# lo escrito en la maqueta publicada y lo exportado deben coincidir
s = open(P+'/07_Maqueta_3D/maqueta_3d_rengo.html', encoding='utf-8').read(); D = {m['k']: m for m in json.JSONDecoder().raw_decode(s[s.index('"MP":{"g"')+5:])[0]['m']}
mal = [m['k'] for m in R['m'] if (m['t'], m['d'], m.get('l')) != (D[m['k']]['t'], D[m['k']]['d'], D[m['k']].get('l')) and json.dumps(m.get('l')) != json.dumps(D[m['k']].get('l'))]
print(len(R['m']), 'mapas; distintos de la maqueta:', mal, '; KB', sum(os.path.getsize(O+'/'+f) for f in os.listdir(O))//1024)
