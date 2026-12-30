#!/usr/bin/env python3
"""Pruebas de consistencia sobre la base terminada. Escribe 10_Control_de_Calidad/pruebas.json."""
import sqlite3,json,re,sys,datetime
from comun import *
C=sqlite3.connect(BD/'Base_Historica_Rengo.sqlite');u=lambda s:C.execute(s).fetchone()[0];P=[]
def t(n,x,ok=lambda v:v==0):P.append(dict(prueba=n,resultado=x,correcta=bool(ok(x))))
O='"10_observaciones"'
t('Observaciones sin documento o sin página',u(f'select count(*) from {O} where id_documento is null or pagina_pdf is null'))
t('Observaciones sin texto de respaldo',u(f"select count(*) from {O} where coalesce(fragmento_respaldo,'')=''"))
t('Identificadores de observación repetidos',u(f'select count(*)-count(distinct id_observacion) from {O}'))
t('Páginas citadas que no existen en el documento',u(f'select count(*) from {O} o join "01_documentos" d using(id_documento) where o.pagina_pdf>d.numero_paginas or o.pagina_pdf<1'))
t('Montos negativos fuera de resultado, deuda o variación',u(f"select count(*) from {O} where codigo like 'FIN%' and codigo not in ('FIN_007','FIN_008') and valor_numerico<0"))
t('Porcentajes de catálogo fuera de 0 a 200',u(f"select count(*) from {O} where codigo is not null and unidad='%' and (valor_numerico<0 or valor_numerico>200)"))
t('Series con más de un dato por año y área',u('select count(*) from (select 1 from "11_series_referencia" group by codigo,area,anio having count(*)>1)'))
t('Series con datos de nivel C',u(f'select count(*) from "11_series_referencia" join {O} using(id_observacion) where nivel_confianza=\'C\''))
t('Series con datos de nivel D (excepción declarada: ingresos 2010)',u(f'select count(*) from "11_series_referencia" join {O} using(id_observacion) where nivel_confianza=\'D\''),lambda v:v<=1)
t('Estados de proyecto sin proyecto',u('select count(*) from "08_proyectos_estados" where id_proyecto not in (select id_proyecto from "07_proyectos")'))
rut=re.compile(r'\b\d{1,2}\.?\d{3}\.?\d{3}\s?-\s?[\dkK]\b|\S+@\S+\.\S+|\+56\s?9');n=0
for k in('10_observaciones','07_proyectos','08_proyectos_estados','05_programas','06_programas_menciones','34_convenios','35_hitos','04_unidades_historicas'):
    for r in C.execute(f'select * from "{k}"'):n+=any(isinstance(x,str) and not x.startswith('http') and rut.search(x) for x in r)
t('Registros con RUT, correo o teléfono',n)
S={(c,a,y):v for c,a,y,v in C.execute(f'select s.codigo,s.area,s.anio,o.valor_numerico from "11_series_referencia" s join {O} o using(id_observacion)')}
malo=[y for y in range(2012,2022) if all((c,'municipal',y) in S for c in('FIN_003','FIN_004','FIN_006','FIN_008')) and abs(S['FIN_003','municipal',y]+S['FIN_006','municipal',y]-S['FIN_004','municipal',y]-S['FIN_008','municipal',y])>2e6]
t('Años 2012-2021 en que ingresos + saldo inicial - gastos difiere del resultado en más de $2 millones',len(malo))
if malo:print('  años:',malo)
for p in P:print('correcta ' if p['correcta'] else 'REVISAR  ',p['prueba'],'→',p['resultado'])
(RAIZ/'10_Control_de_Calidad/pruebas.json').write_text(json.dumps(dict(fecha=str(datetime.date.today()),pruebas=P),ensure_ascii=False,indent=1))
sys.exit(any(not p['correcta'] for p in P))
