#!/usr/bin/env python3
"""Escribe 09_Metodologia/series_publicadas.tsv: un solo dato de referencia por indicador, año y área.
La elección es explícita (REF). Los códigos FIN_ sin elección toman la lectura visual (nivel A).
Para agregar un año, sume el valor en REF y vuelva a ejecutar este archivo y generar_base_maestra.py."""
import json,csv,collections
from pathlib import Path
R=Path(__file__).resolve().parent.parent
O=json.load(open(R/'07_Bases_de_Datos/intermedio.json'))['obs']
def s(a,*v):return {a+i:x for i,x in enumerate(v) if x is not None}
N=None
REF={
'SAL_001':s(2010,41912,43107,45594,45942,46506,46595,48468,49896,50943,52860,54077,55583,57137,58888,61316,63840),
'SAL_002':s(2012,188425,259127,306828,316644,319409,325058,352375,449342),
'SAL_005':s(2012,6295,7409,8476,8532,8740,9059,13779,11842,13009,13150,13932,15714,17197,18369),
'SAL_006':s(2010,1454823204,1758298092,2146807468,2391781104,2618722776,3018518964,3514550928,3996265512,4470140088,4937225120,5740131749,6564847822,7599512064,9027181080),
'SAL_009':s(2016,863,1147,1997,3030,3662,4893,6435,8751,N,12509),
'EDU_001':s(2011,9310,8929,9050,9117,N,9701,9735,9844,9327,9001,9227,9229,9376,9481,9766),
'EDU_002':s(2013,27,27,N,27,27,27,27,27,27,27,27,27,27),
'EDU_003':s(2013,604,604,604,604,586,592,N,N,697,699,698),
'EDU_006':s(2016,92.2,92.3,N,93.62,N,92.56),
'EDU_007':s(2016,3111006000,3444677000,3474949000,3548727000,N,3600000000,3733826518,4973798755,5330326859),
'EDU_008':s(2010,170932345,189812588,194376590,208639273,843284538,897174246,998759348,1203629193,1287883000,1339333919,1245462880,1085462880,844975695,703303000,829897540),
'EDU_009':s(2012,431,405,611,931,1173,1218,1304,1322,1109,1204,1238,1506,1679),
'EDU_010':s(2014,7,N,N,N,7,7,7,7,7,7,7,7),
'EDU_011':s(2014,520,430,520,500,464,460,468,451,434,450,438,412),
'EDU_012':s(2013,600,500,550,660,1100,1200,800,N,802,912,1017,1120),
'EDU_013':s(2016,8641277000,9511568011,N,N,N,12359240443,12393637880,14365653195),
'DEL_001':s(2018,2500,2722,N,1613,1306,1883,N,2330),
'DEL_003':{2011:579,2013:164,2018:785,2019:763,2022:1054,2023:1100},
'DEL_004':{2016:211,2019:211,2023:211,2025:211},
'DID_003':s(2016,130779812,87043297,63112074,12440444,58337062,40181636,104014603,75635213,N,295412445),
'DID_010':s(2010,79,82,N,101,102,104,105),
'DID_012':s(2010,29475790,31920663,N,33523350,N,30000000,30000000,30000000,20000000,N,N,20000000,30000000,40000000,40000000,58500000),
'DID_013':{2011:49,2017:56,2019:58,2022:60,2023:60,2024:60},
'DID_018':s(2022,150,140,201,230),
'ORG_005':{2013:49,2014:63,2016:67,2022:43,2023:43},
'CTL_002':s(2010,62,93,N,N,N,N,61,112,89,79,104,95,89,98,62,76),
'DOM_001':s(2011,199,N,181,181,241,176,291,171,201,N,129,133,N,N,173),
'DOM_002':s(2013,106,200,153,128,175,193,172,155,N,106,N,N,148),
'DOM_003':s(2013,40940.66,50888.5,49259.05,50313.66,30554.88,68020.5,64929,123120,N,68251,N,N,11339.41),
'DOM_004':s(2011,56597954,N,46388424,63345081,34373170,50122058,43622826,79947803,172586492,77413013,206682334,113767948,240024227,198769018,271519649),
'DOM_005':s(2011,26,N,24,24,21,25,22,43,31,N,24,18),
'INN_001':s(2012,16.41,53.56,57.1,84.57,94.97,79.77,90.73,100,85.61,92.86,92.86,88.8,97.89,91.07),
'INN_003':s(2013,33.3,N,45.3,75.6,65.7,85,82.6,86.5,90.9,91.81,N,80,84.5),
'INN_005':s(2015,77.74,84.8,73.38,98,99),
'JPL_003':s(2012,207921530,143211541,144405359,195699514),
'MA_006':s(2016,584928251,754515724,672097795,795720490,786322622,1161310512,1090063395,1232447693,N,1402059638),
'SEG_001':{2014:34,2016:53,2017:53,2018:56,2022:100,2023:100},
'TRA_001':s(2011,9282,N,12033,13738,14835,N,N,N,18263,19456,20043,21046,22813,N,21833),
'TRA_002':{2011:3474,2013:3217,2014:2954,2015:3493,2022:3578,2023:5331,2025:6957},
'TRA_004':s(2011,45394441,N,46353096,47792819,53236873,67678677,71152288,79115749,76424610,49862346,86207837,78760328,127615514,N,153343433),
'FIN_016|municipal':s(2010,369132000,378306000,441607000,527194000,608790855,691762982,700119229,782164237,884810707,945981966,927961924,1014302073,1244221573,1484894735,N,1806724307),
'FIN_024|educacion':s(2010,200000000,514200978,1155536000,589000000,920161752,43000000,0,0,25000000,0,0,0,0,32938455),
'FIN_003|municipal':s(2010,5367517000,6656065000,5815139000,5945675000,7323686000,9582473000,9986392820,8325171325,9575050994,10583023288,9997125378,11172289876,14189425515,16843047928,17779014980,20766878400),
'FIN_004|municipal':s(2010,5121328527,6022880000,6992818000,6673290000,7973535000,9499617000,9948936814,8774389019,10020166612,10536121948,9724368296,10552694624,12546615891,15316815108,18497695317,21814318229),
'FIN_006|municipal':s(2012,872760000,194390000,485461000,482653000,762816000,1011381000,814019000,602776000,898708000,1466003000),
'FIN_008|municipal':s(2010,541252000,621920000,-304814000,-533225000,-164338000,565508000,800272000,562163000,368903000,649677340,1171465000,2085599000,1642809624,N,N,5832124383),
'FIN_009|municipal':s(2010,224560000,278510000,540785000,467983000,804366000,289531000,211109000,251855000,233869000,249033000,294538000,196487000,651631898,737723672,N,849574846),
'FIN_012|consolidado':s(2015,10674759966,13379787676,14444244499,15742412647,16874743493,17854084885,20006131687,28305781199,31490265848,34255757625),
}
NOTA={('EDU_001',2018):'El documento dice «más de 9.844».',('EDU_001',2019):'Matrícula efectiva. La misma cuenta informa además «más de 9.866» matriculados.',('EDU_007',2021):'El documento dice «más de $3.600 millones».',
('DOM_003',2025):'Superficie muy menor a la de años anteriores con un número similar de recepciones. Conviene que la Dirección de Obras la confirme.',('DOM_003',2020):'Casi duplica los años vecinos. Conviene que la Dirección de Obras la confirme.',
('SAL_005',2018):'La tabla registra un alza en 2018 y una baja en 2019. Conviene que Salud lo confirme.',('FIN_003',2010):'El documento omite los tres últimos dígitos en este total. Se interpreta en miles de pesos por la suma de sus componentes.',
('FIN_003',2013):'Cierre informado por las cuentas posteriores. La cuenta 2013 publicó $7.449.097.000, que incluye saldo inicial.',('FIN_004',2013):'Cierre informado por las cuentas posteriores. La cuenta 2013 publicó $7.342.813.000.',
('FIN_012',2015):'El documento la rotula como patrimonio del Estado.',('FIN_012',2022):'El documento la rotula municipal. Se agrupa aquí porque la cifra de 2023 con el mismo rótulo coincide con la consolidada.',
('FIN_003',2025):'No incluye el saldo inicial de caja.',('FIN_008',2025):'Superávit según registros contables.',('INN_003',2016):'La cuenta 2016 dice 75,6 % y la de 2023 dice 76,6 %. La cuenta 2018 invierte los valores de 2016 y 2017.',
('EDU_011',2025):'La misma cuenta informa además 320 en la tabla por jardín, que registra un plan de mitigación.',('EDU_001',2020):'La cuenta 2025 informa 9.043.',('DID_010',2015):'Dato incluido en la cuenta de 2015.',('DID_012',2025):'Monto total estimado a repartir.',('DID_003',2019):'La cuenta 2019 informa además $55.159.643 de aporte municipal en ayudas sociales.'}
for a in range(2016,2026):NOTA.setdefault(('DID_003',a),'Partida contable «asistencia social a personas naturales».')
for a in (2022,2023):NOTA[('SEG_001',a)]='El documento dice «más de 100».'
G=collections.defaultdict(list)
for o in O:
    if o['codigo']:G[(o['codigo'],o['anio_gestion'])].append(o)
def mejor(c,a,x,ar):
    L=[o for o in G[(c,a)] if abs(o['valor_numerico']-x)<=max(1e-6,abs(x)*1e-7)]
    if not L:return None
    return min(L,key=lambda o:(ar is not None and o['area_financiera']!=ar,'ABCD'.index(o['nivel_confianza']),bool(o['lugar']),o['anio_documento']!=a,o['id_documento'],o['pagina_pdf']))
F=[];hechos=set()
for k,v in REF.items():
    c,_,ar=k.partition('|');ar=ar or None
    for a,x in v.items():
        o=mejor(c,a,x,ar);hechos.add((c,ar,a))
        if not o:print('FALTA',c,a,x);continue
        if o['nivel_confianza'] in 'CD':print('nivel',o['nivel_confianza'],c,a,x,o['id_documento'],o['pagina_pdf'],(o['observaciones'] or '')[:140])
        # Leídas a la vista en la revisión de esta serie, salvo la cifra interpretada de ingresos 2010.
        F.append((c,a,ar or '',o['id_observacion'],NOTA.get((c,a),''),'A' if o['nivel_confianza'] in 'CD' and (c,a)!=('FIN_003',2010) else ''))
for (c,a),L in sorted(G.items()):
    if not c.startswith('FIN') or not 2010<=a<=2025:continue
    for ar in ('municipal','salud','educacion','consolidado'):
        if (c,ar,a) in hechos:continue
        X=[o for o in L if o['area_financiera']==ar and o['nivel_confianza']=='A' and not o['lugar']]
        if not X:continue
        # 2013: los totales de referencia son los del cierre informado en la cuenta 2015; el detalle sigue la misma fuente.
        X.sort(key=lambda o:(o['id_documento']!='CP2015C' if a==2013 else o['anio_documento']!=a))
        if len({o['valor_numerico'] for o in X})>1:print('VARIOS',c,ar,a,sorted({(o['valor_numerico'],o['nombre_original'][:50],o['id_documento'],o['pagina_pdf']) for o in X}))
        F.append((c,a,ar,X[0]['id_observacion'],NOTA.get((c,a),''),''))
with open(R/'09_Metodologia/series_publicadas.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['codigo','anio','area','id_observacion','nota','nivel']);w.writerows(sorted(F))
print(len(F),'datos de referencia en',len({(f[0],f[2]) for f in F}),'series')
