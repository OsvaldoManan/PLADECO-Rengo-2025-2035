# -*- coding: utf-8 -*-
"""Arma inteligencia/atlas.json: título, descripción, límites, fuente y leyenda salen de la maqueta 3D (07_Maqueta_3D), sin cambios.
Aquí solo se agrega institución, año, cobertura, tipo y la capa que permite ver el mapa en 2D. Uso: python3 atlas.py"""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(A); N = '07_Maqueta_3D/datos/nuevas/'
s = open(P+'/07_Maqueta_3D/maqueta_3d_rengo.html', encoding='utf-8').read()
i = s.index('"MP":{"g"')+5; M, _ = json.JSONDecoder().raw_decode(s[i:])
I, C, T = 'instituciones/', 'ciudad/', 'tiempo/'; NA = 'naturaleza/'
INE, MINVU, MINSAL, MOP, MMA, OSM, DGA = 'INE', 'Ministerio de Vivienda y Urbanismo', 'Ministerio de Salud', 'Ministerio de Obras Públicas', 'Ministerio del Medio Ambiente', 'OpenStreetMap', 'Dirección General de Aguas'
SAT = 'Agencias espaciales y universidades'
Z, P_, L, R = 'Zonas', 'Puntos', 'Líneas', 'Imagen de satélite'
# clave: institución, año para ordenar, período, cobertura, tipo, archivo 2D
D = {'mayores': (INE, 2024, '2024', 'Comuna', Z, 'censo'), 'ninez': (INE, 2024, '2024', 'Comuna', Z, 'censo'), 'escolaridad': (INE, 2024, '2024', 'Comuna', Z, 'censo'), 'internet': (INE, 2024, '2024', 'Comuna', Z, 'censo'),
 'agua_red': (INE, 2024, '2024', 'Comuna', Z, 'censo'), 'hacinamiento': (INE, 2024, '2024', 'Comuna', Z, 'censo'), 'mayores_calor': (INE, 2026, '2022 a 2026', 'Comuna', Z, 'censo'),
 'deficit': (MINVU, 2024, '2024', 'Comuna', Z, I+'deficit_habitacional_2024.geojson'), 'vivienda_social': (MINVU, 0, 'Sin fecha declarada', 'Comuna', Z, I+'vivienda_social.geojson'), 'barrios': (MINVU, 2026, '2006 a 2019', 'Barrios del programa', Z, I+'barrios_programa.geojson'),
 'unidades_vecinales': ('Ministerio de Desarrollo Social y Familia', 0, 'Sin fecha declarada', 'Comuna', Z, 'nucleo/unidades-vecinales.geojson'), 'areas_verdes': (MINVU, 2020, '2020', 'Zonas urbanas', Z, I+'areas_verdes.geojson'),
 'salud': (MINSAL, 2026, '2026', 'Comuna', P_, I+'red_salud_emergencia.geojson'), 'hospital': (MINSAL, 2025, '2025', 'Comuna', P_, I+'tiempo_hospital.geojson'), 'farmacias': (MINSAL, 2026, '2026', 'Comuna', P_, C+'farmacias.geojson'), 'jardines': ('Ministerio de Educación', 2025, '2021 y 2025', 'Comuna', P_, C+'jardines_infantiles.geojson'),
 'agua_potable': (MOP, 2026, '2026', 'Comuna', Z, C+'agua_potable_areas.geojson'), 'reciclaje': (MMA, 2026, '2026', 'Comuna', P_, C+'puntos_reciclaje.geojson'),
 'caminos': (MOP, 2026, '2026', 'Caminos públicos', L, C+'red_vial_mop.geojson'), 'pavimento': (MOP, 2019, '2019', 'Caminos públicos', L, I+'estado_pavimento.geojson'), 'transito': (MOP, 2025, '2025', 'Caminos públicos', P_, C+'transito_diario_mop.geojson'), 'transporte': (OSM, 2026, '2026', 'Comuna', P_, C+'transporte_publico.geojson'),
 'ciclovias': (OSM, 2026, '2025 y 2026', 'Comuna', L, C+'ciclovias.geojson'), 'bencineras': (OSM, 2026, '2026', 'Comuna', P_, C+'bencineras.geojson'), 'siniestros': ('CONASET', 2024, '2020 a 2024', 'Comuna', P_, 'seguridad-vial.json'),
 'puntos_criticos': (MINSAL, 2026, '2026', 'Comuna', P_, I+'puntos_criticos_invierno_2026.geojson'), 'aguas_lluvias': (MINVU, 2026, '2026', 'Zonas urbanas', P_, I+'aguas_lluvias.geojson'), 'inundacion_2023': (MINSAL, 2023, '2023', 'Comuna', Z, I+'inundacion_2023.geojson'),
 'quemas': (SAT, 2026, '2000 a 2026', 'Comuna', R, T+'areas_quemadas'), 'sismos': ('Servicio Geológico de Estados Unidos', 2025, '1972 a 2025', 'Más allá de la comuna', P_, NA+'sismos.geojson'), 'fallas': ('Publicaciones científicas', 2021, '2020 y 2021', 'Comuna', L, NA+'fallas_posibles.geojson'), 'obras_mop': (MOP, 2026, '2026', 'Comuna', P_, I+'obras_emergencias_mop.geojson'),
 'canales': ('Comisión Nacional de Riego', 2020, '2020', 'Comuna', L, NA+'canales_riego.geojson'), 'bocatomas': ('Comisión Nacional de Riego', 2022, '2022', 'Comuna', P_, I+'bocatomas.geojson'), 'estaciones': (DGA, 2023, '2022 y 2023', 'Más allá de la comuna', P_, NA+'estaciones_agua_clima.geojson'), 'subcuencas': (DGA, 0, 'Sin fecha declarada', 'Comuna', Z, NA+'subcuencas.geojson'),
 'aguas': (DGA, 2026, '2026', 'Comuna', Z, NA+'aguas_restringidas.geojson'), 'humedales': (MMA, 2024, '2024', 'Comuna', Z, NA+'humedales.geojson'), 'glaciares': (DGA, 2022, '2022', 'Más allá de la comuna', Z, NA+'glaciares.geojson'),
 'cobertura': (SAT, 2021, '2021', 'Comuna', R, NA+'cobertura_suelo_30m'), 'pendiente': (SAT, 2015, '2011 a 2015', 'Comuna', R, NA+'pendiente_30m'), 'biodiversidad': (MMA, 2020, '2020', 'Comuna', Z, NA+'naturaleza_protegida.geojson'), 'ecosistemas': (MMA, 2017, '2017', 'Comuna', Z, NA+'ecosistemas_potenciales.geojson'), 'calor': (SAT, 2026, '2022 a 2026', 'Comuna', R, T+'calor_superficie_verano'),
 'aire': (MMA, 2025, '2017 a 2025', 'Estación Rengo', P_, C+'calidad_del_aire.geojson'), 'otono': (SAT, 2026, 'mayo de 2026', 'Comuna', R, T+'sentinel2_otono_20m'), 'invierno': (SAT, 2025, 'agosto de 2025', 'Comuna', R, T+'sentinel2_invierno_20m'), 'primavera': (SAT, 2025, 'octubre de 2025', 'Comuna', R, T+'sentinel2_primavera_20m'),
 'atractivos': ('Servicio Nacional de Turismo', 2025, '2025', 'Comuna', P_, I+'atractivos_turisticos.geojson'), 'mineria': ('Servicio Nacional de Geología y Minería', 2025, '2025', 'Comuna', P_, I+'faenas_mineras.geojson'), 'electrica': ('Ministerio de Energía', 2026, '2018 a 2026', 'Comuna', L, C+'red_electrica.geojson'), 'solares': (OSM, 2026, '2024 a 2026', 'Comuna', Z, C+'centrales_solares.geojson'), 'ambiental': ('Superintendencia del Medio Ambiente', 2015, 'hasta 2015', 'Comuna', P_, C+'proyectos_evaluacion_ambiental.geojson'),
 'limite_urbano': (MINVU, 2022, '1993 a 2022', 'Zonas urbanas', Z, I+'limite_urbano_consolidado.geojson'), 'crecimiento': (SAT, 2015, '1985 a 2015', 'Comuna', R, T+'crecimiento_urbano'), 'edificios_nuevos': (SAT, 2023, '2016 a 2023', 'Comuna', R, T+'edificios_2016_2023'), 'arboles': (SAT, 2025, '2001 a 2025', 'Comuna', R, T+'perdida_arboles'), 'luces': (SAT, 2024, '2014 y 2024', 'Comuna', R, T+'luces_2024')}
assert set(D) == {m['k'] for m in M['m']}, set(D) ^ {m['k'] for m in M['m']}
lim = {}
for a in ('ciudad', 'instituciones', 'naturaleza', 'tiempo'):
    f = json.load(open(P+'/'+N+a+'/ficha.json'))
    for x in (f if isinstance(f, list) else f.get('capas', [])): lim[x['archivo'].split(' ')[0].split('.')[0]] = x.get('licencia')
o = []
for m in M['m']:
    d = D[m['k']]; f = d[5]
    if not (f == 'censo' or f.startswith(('nucleo/', 'seguridad'))): f = N+f+('' if '.' in f.split('/')[-1] else '.jpg' if 'sentinel' in f else '.png')
    if f != 'censo': assert os.path.exists(P+'/'+f), f
    x = {'k': m['k'], 'g': m.get('g'), 't': m['t'], 'd': m['d'], 'n': m['n'], 'f': m['f'], 'u': m.get('u'), 'l': m.get('l') or [], 'i': d[0], 'a': d[1], 'p': d[2], 'c': d[3], 'r': d[4], 'v': f, 'lic': lim.get(d[5].split('/')[-1].split('.')[0])}
    if m.get('b'): x['b'] = m['b']; x['bu'] = m.get('bu')
    if m['k'] == 'limite_urbano': x['y'] = m['y']
    o.append(x)
json.dump({'g': M['g'], 'm': o}, open(A+'/atlas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(o), 'mapas')
