#!/usr/bin/env python3
"""Panel para investigación: una fila por año, entidad y variable, y ejemplos para abrirlo en otros programas. Uso: python3 panel.py (después de consistencia.py)
No rellena nada: si falta el dato, «valor» queda vacío y «estado» dice por qué. Escribe Panel_Rengo_2010_2025.csv e Importar_Datos_Rengo.zip en datos-abiertos/historico."""
import csv,json,re,zipfile,collections
import exportar_portal as X
D=X.D;S=X.S;J=lambda n:json.loads((S/n).read_text());B=J('base.json');P=J('proyectos.json');Q=J('programas.json')['prog'];C=J('control.json')
AN=range(2010,2026);DOC=B['docs'];hay={d['a'] for d in DOC};nd=lambda i:DOC[i]['nf'].replace('_',' ').replace('.pdf','');DIR={d['k']:d['n'] for d in B['dirs']}
LOC={t['id']:t['n'] for t in json.loads(re.search(r'TERRITORIOS\s*=\s*(\{.*\})',(X.S.parents[1]/'nucleo/territorios.js').read_text(),re.S).group(1))['loc']}
CAB=['anio','tipo_entidad','codigo_entidad','entidad','variable','nombre_variable','valor','valor_pesos_2025','unidad','estado','confianza','documento','pagina']
COF={'NR':'SD','ND':'SD','DOC':'SDOC','INC':'NC','ILEG':'OCR'}
def filas():
    F=[]
    for s in B['series']:
        v={p[0]:p for p in s['p']};a=s.get('a') or '';fal=B['falt'].get(s['c']+'|'+a,{});base=['comuna','06115','Rengo',s['c']+('_'+a if a else ''),s['n']+(', área '+a if a else '')]
        for y in AN:
            p=v.get(y)
            if p:F.append([y,*base,p[1],p[2] if s['u']=='CLP' and p[2] is not None else '',s['u'],'OCR' if p[5]=='D' else 'REC' if DOC[p[3]]['a']!=y else 'OK',p[5],nd(p[3]),p[4]])
            else:F.append([y,*base,'','',s['u'],COF.get(fal.get(str(y)),'SD' if y in hay else 'SDOC'),'','',''])
    def cuenta(t,E,var,nom,f):
        for k,n in E.items():
            for y in AN:F.append([y,t,k,n,var,nom,f(k,y) if y in hay else '','','cantidad','OK' if y in hay else 'SDOC','','',''])
    yp=lambda p:{e[0] for e in p[13]};pd=collections.Counter((p[9],y) for p in P for y in yp(p));gd=collections.Counter((g[1],y) for g in Q for y in set(g[3]));pl=collections.Counter((l,y) for p in P for l in {x[0] for x in p[14]} for y in yp(p))
    cuenta('direccion',DIR,'proyectos','Proyectos que nombra la cuenta',lambda k,y:pd[k,y]);cuenta('direccion',DIR,'programas','Programas que nombra la cuenta',lambda k,y:gd[k,y]);cuenta('localidad',LOC,'proyectos','Proyectos asociados que nombra la cuenta',lambda k,y:pl[k,y])
    # un programa que la cuenta no nombra es SD: la ausencia no prueba que haya terminado
    for g in Q:
        for y in AN:s=y in g[3];F.append([y,'programa','PRG-'+g[7],g[0],'aparece','La cuenta lo nombra',1 if s else '','','sí = 1','OK' if s else 'SD' if y in hay else 'SDOC','','',''])
    return F
LEE='''Panel del Observatorio Histórico de Rengo, 2010 a 2025
Archivo: Panel_Rengo_2010_2025.csv (UTF-8 con BOM, separado por comas, decimales con punto)

Una fila por año, entidad y variable.
tipo_entidad: comuna, direccion, localidad o programa.
estado: OK dato disponible; REC recuperado desde otra cuenta; SD sin dato; SDOC no se encontró la cuenta; NC no comparable; OCR lectura dudosa.
Un valor vacío es ausencia de información. No lo reemplace por cero.
Un cero en «proyectos» significa que la cuenta existe y no nombra ninguno. No prueba que no hubiera obras.
valor_pesos_2025 descuenta la inflación con el IPC del INE. Solo existe para montos.

Cómo citar: Municipalidad de Rengo. (2026). Observatorio histórico de la gestión municipal de Rengo [Conjunto de datos]. Portal PLADECO 2025-2035. https://osvaldomanan.github.io/PLADECO-Rengo-2025-2035/Portal_PLADECO/
Licencia: CC BY-SA 4.0

QGIS: Capa > Añadir capa vectorial > elija Ubicacion_Proyectos.geojson. El sistema de coordenadas es EPSG:4326. Los puntos son recintos, calles o poblaciones, no la obra exacta.
Gephi: Archivo > Abrir > elija el GraphML que descarga la vista «Red de gobernanza». Importe como red no dirigida.
Power BI: use el archivo power_bi.pq en Editor avanzado y cambie la ruta.
Looker Studio: Crear > Fuente de datos > Carga de archivos > elija el CSV. Defina «anio» como Año y deje «valor» como Número.
Se comprobaron los ejemplos de R y de Python. Los de Stata, SPSS y Power BI se escribieron según su documentación y no se han ejecutado.
'''
EJ={'LEEME.txt':LEE,
'ejemplo.py':'''# Solo usa la biblioteca estándar de Python 3
import csv
with open("Panel_Rengo_2010_2025.csv", encoding="utf-8-sig", newline="") as f:
    filas = list(csv.DictReader(f))
# ingresos municipales, en pesos de 2025. Los años sin dato quedan como None
serie = {int(r["anio"]): float(r["valor_pesos_2025"]) if r["valor_pesos_2025"] else None
         for r in filas if r["variable"] == "FIN_003_municipal"}
for anio, valor in sorted(serie.items()):
    print(anio, "sin dato" if valor is None else round(valor / 1e6), "millones" if valor else "")
''',
'ejemplo.R':'''# R base, sin paquetes adicionales
# «encoding» sirve en cualquier equipo; la primera columna se renombra por la marca inicial del archivo
panel <- read.csv("Panel_Rengo_2010_2025.csv", encoding = "UTF-8", na.strings = "", stringsAsFactors = FALSE)
names(panel)[1] <- "anio"
panel$codigo_entidad <- sub("^6115$", "06115", panel$codigo_entidad)
ing <- subset(panel, variable == "FIN_003_municipal", select = c(anio, valor_pesos_2025, estado))
print(ing)
# panel ancho: una fila por año y una columna por variable de la comuna
com <- subset(panel, tipo_entidad == "comuna", select = c(anio, variable, valor))
ancho <- reshape(com, idvar = "anio", timevar = "variable", direction = "wide")
cat("Panel ancho:", nrow(ancho), "años y", ncol(ancho) - 1, "variables\\n")
''',
'ejemplo.do':'''* Stata 14 o superior
import delimited "Panel_Rengo_2010_2025.csv", encoding("utf-8") varnames(1) stringcols(3) clear
keep if tipo_entidad == "comuna"
encode variable, gen(id_variable)
xtset id_variable anio
list anio valor_pesos_2025 estado if variable == "FIN_003_municipal"
''',
'ejemplo.sps':'''* SPSS. Cambie la ruta del archivo.
SET DECIMAL=DOT.
GET DATA /TYPE=TXT /FILE="Panel_Rengo_2010_2025.csv" /ENCODING="UTF8" /DELCASE=LINE /DELIMITERS="," /QUALIFIER='"' /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=anio F4.0 tipo_entidad A12 codigo_entidad A40 entidad A200 variable A40 nombre_variable A120 valor F20.2 valor_pesos_2025 F20.2 unidad A40 estado A6 confianza A2 documento A120 pagina F5.0.
EXECUTE.
SELECT IF variable="FIN_003_municipal".
LIST anio valor_pesos_2025 estado.
''',
'power_bi.pq':'''let
    Origen = Csv.Document(File.Contents("C:\\\\Datos\\\\Panel_Rengo_2010_2025.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Titulos = Table.PromoteHeaders(Origen, [PromoteAllScalars=true]),
    Tipos = Table.TransformColumnTypes(Titulos, {{"anio", Int64.Type}, {"codigo_entidad", type text}, {"valor", type number}, {"valor_pesos_2025", type number}, {"pagina", Int64.Type}}, "en-US")
in
    Tipos
'''}
if __name__=='__main__':
    F=filas();f=D/'Panel_Rengo_2010_2025.csv'
    with open(f,'w',encoding='utf-8-sig',newline='') as h:w=csv.writer(h);w.writerow(CAB);w.writerows(F)
    with zipfile.ZipFile(D/'Importar_Datos_Rengo.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,t in EJ.items():z.writestr(n,t)
    X.esc(S/'panel.json',dict(filas=len(F),var=collections.Counter(r[1] for r in F),estado=collections.Counter(r[9] for r in F),ej=EJ));print(len(F),collections.Counter(r[9] for r in F))
