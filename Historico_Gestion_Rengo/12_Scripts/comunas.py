#!/usr/bin/env python3
"""Comparador de las 33 comunas de O'Higgins, desde los Reportes Comunales de la Biblioteca del Congreso Nacional (BCN).
  python3 comunas.py DIR [AÑO]    lee DIR/c6101.html … c6310.html; si un archivo falta, lo descarga con una pausa de un segundo
Cada indicador conserva su fuente primaria (INE, CASEN, SII, SINIM, MINSAL, MINEDUC). Un guion o una celda vacía queda sin dato: nunca pasa a cero."""
import re,sys,html,json,subprocess,time,datetime
from pathlib import Path
R=Path(__file__).resolve().parents[1];P=R.parent/'Portal_PLADECO'
ID=[6100+i for i in range(1,18)]+[6200+i for i in range(1,7)]+[6300+i for i in range(1,11)]
EX=[7304,7404,7406,9211] # Molina, Parral, San Javier y Victoria: comunas de otras regiones pedidas para comparar
Y3=[2023,2024,2025]
# código, tema, nombre, unidad, sección, patrón de la fila ('' = la fila de la comuna), columnas, años, fuente, nota
I=[('pob','Población','Población censada','personas','1.1','',[0,1],[2017,2024],'INE, Censos 2017 y 2024',''),
('may','Población','Personas de 65 años o más','%','1.3','65 o mas',[2],[2024],'INE, Censo 2024','Parte de la población de la comuna'),
('nin','Población','Niñas y niños de 0 a 14 años','%','1.3','0 a 14',[2],[2024],'INE, Censo 2024','Parte de la población de la comuna'),
('rur','Territorio','Población rural','%','1.5','',[3],[2024],'INE, Censo 2024',''),
('sup','Territorio','Superficie','km²','sup','',[0],[2026],'BCN, Reportes Comunales',''),
('dis','Población','Personas con discapacidad','%','1.6','',[4],[2024],'INE, Censo 2024','Población de 5 años o más'),
('pin','Condiciones de vida','Pobreza por ingresos','%','2.1','',[0],[2024],'MDSF, CASEN 2024, metodología 2024','Estimación de encuesta. No se compara con mediciones anteriores'),
('pmu','Condiciones de vida','Pobreza multidimensional','%','2.1','',[1],[2024],'MDSF, CASEN 2024, metodología 2024','Estimación de encuesta. No se compara con mediciones anteriores'),
('ser','Condiciones de vida','Personas en hogares sin servicios básicos','%','2.2','',[0],[2026],'MDSF, Registro Social de Hogares, junio de 2026','Solo quienes están en el registro'),
('hac','Condiciones de vida','Hogares hacinados','%','2.2','',[1],[2026],'MDSF, Registro Social de Hogares, junio de 2026','Solo quienes están en el registro'),
('aps','Salud','Población inscrita en salud primaria','personas','3.2','*',[0],[2025],'FONASA, diciembre de 2025',''),
('mat','Educación','Matrícula escolar total','estudiantes','4.2','Matricula Total',[0,1],[2023,2025],'MINEDUC, Centro de Estudios',''),
('mam','Educación','Matrícula escolar municipal','estudiantes','4.2','Matricula Municipal',[0,1],[2023,2025],'MINEDUC, Centro de Estudios','Algunas comunas ya traspasaron sus escuelas a un Servicio Local'),
('esc','Educación','Años de escolaridad promedio','años','4.7','',[0],[2024],'INE, Censo 2024',''),
('emp','Economía','Empresas','empresas','5.1','Total',[0,1,2],[2022,2023,2024],'SII, Estadísticas de Empresas','Cuenta a la empresa en la comuna de su casa matriz'),
('tra','Economía','Trabajadores dependientes informados','personas','5.2','Total',[0,1,2],[2022,2023,2024],'SII, Estadísticas de Empresas','Por la comuna de la empresa, no por donde vive el trabajador'),
('ing','Finanzas municipales','Ingresos municipales percibidos','CLP','6.1','Ingresos Municipales (Ingreso Total Percibido)',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año'),
('ipp','Finanzas municipales','Ingresos propios permanentes','CLP','6.1','Ingresos Propios Permanentes (IPP) (M$)',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año'),
('fcm','Finanzas municipales','Fondo Común Municipal recibido','CLP','6.1','Ingresos por Fondo Común Municipal',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año'),
('dfc','Finanzas municipales','Fondo Común en los ingresos','%','6.2','Participación del Fondo Común Municipal',[0,1,2],Y3,'SUBDERE, SINIM',''),
('dip','Finanzas municipales','Ingresos propios en los ingresos','%','6.2','Participación de Ingresos Propios Permanentes',[0,1,2],Y3,'SUBDERE, SINIM',''),
('dpp','Finanzas municipales','Presupuesto disponible por habitante','CLP','6.1','Disponibilidad Presupuestaria Municipal por Habitante',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año. Lo calcula el SINIM'),
('gas','Finanzas municipales','Gastos municipales devengados','CLP','6.4','Gastos Municipales (Gastos Total Devengado)',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año'),
('gso','Finanzas municipales','Gasto en programas sociales','CLP','6.4','Gastos Municipales Área de Gestión: Programas Sociales',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año. Un cero puede ser un gasto que la municipalidad no clasificó en esta área'),
('ied','Educación','Ingresos de educación municipal','CLP','6.5','Ingresos Educación',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año'),
('isa','Salud','Ingresos de salud municipal','CLP','6.6','Ingresos Salud',[0,1,2],Y3,'SUBDERE, SINIM','Pesos de cada año')]
PER=[('emh','Economía','Empresas por cada 1.000 habitantes','empresas','emp',1000,'SII e INE'),('igh','Finanzas municipales','Ingresos municipales por habitante','CLP','ing',1,'SUBDERE, SINIM, e INE'),('gah','Finanzas municipales','Gastos municipales por habitante','CLP','gas',1,'SUBDERE, SINIM, e INE'),('soh','Finanzas municipales','Gasto en programas sociales por habitante','CLP','gso',1,'SUBDERE, SINIM, e INE'),('den','Territorio','Habitantes por kilómetro cuadrado','personas','sup',0,'INE y BCN')]
def lee(f):
    s=f.read_text('utf8','replace');s=re.sub(r'(?s)<(script|style).*?</\1>','',s);s=re.sub(r'(?i)</?sup>','',s);s=re.sub(r'\s+',' ',s);s=re.sub(r'(?i)</t[dh]>','|',s);s=re.sub(r'(?i)</tr>|<br ?/?>|</p>|</h\d>|</li>|</caption>|</div>|</dd>|</dt>|</span>','\n',s)
    s=html.unescape(re.sub('<[^>]+>','',s));return [re.sub(r'\s+',' ',x).strip() for x in s.split('\n') if x.strip()]
def num(t):
    t=t.strip()
    if not re.fullmatch(r'-?[\d.]+(,\d+)?',t):return None
    return float(t.replace('.','').replace(',','.'))
def comuna(f):
    L=lee(f);nom=re.sub(r' \d{4} - Reportes.*','',next(x for x in L if 'Reportes comunales' in x)).strip();S={};k=None
    for i,x in enumerate(L):
        m=re.match(r'(\d\.\d)\b(?!\d)',x)
        if m:k=m.group(1)
        if k and '|' in x:
            c=[y.strip() for y in x.strip('|').split('|')];S.setdefault(k,[]).append(c)
        if x.endswith('Superficie'):
            n=re.match(r'([\d.,]+) ?km',L[i+1]);S['sup']=[['Comuna de '+nom,n.group(1).replace(',','')]] if n else []
    o={}
    for c,_,n,u,s,pt,cs,ys,_,_ in I:
        r=S.get(s,[]);q=None
        if s=='sup':
            if r:o[c]={2026:float(r[0][1])}
            continue
        for l in r:
            if pt=='' and l[0].startswith('Comuna de') or pt=='*' and num(l[0]) is not None or pt not in('','*') and l[0].lower().startswith(pt.lower()):q=l if pt=='*' else l[1:];break
        if q:
            v={y:num(q[i]) for i,y in zip(cs,ys) if i<len(q)};o[c]={y:x*1000 if u=='CLP' else x for y,x in v.items() if x is not None}
    return nom,o
def main():
    d=Path(sys.argv[1]);an=sys.argv[2] if len(sys.argv)>2 else '2026';d.mkdir(parents=True,exist_ok=True);C=[]
    for i in ID+EX:
        f=d/('c%d.html'%i)
        if not f.exists():
            subprocess.run(['curl','-s','-m','30','-A','archivo-historico/1.0','https://www.bcn.cl/siit/reportescomunales/comunas_v.html?anno=%s&idcom=%d'%(an,i),'-o',str(f)],check=True);time.sleep(1)
        n,o=comuna(f);C.append((i,n,o))
    J=[list(x[:4])+[x[7],x[8],x[9]] for x in I]
    for c,t,n,u,b,k,f in PER:
        ys=next(x[7] for x in I if x[0]==b);J.append([c,t,n,u,[2024] if c=='den' else ys,f,'Cálculo del portal: '+('población del Censo 2024 dividida por la superficie' if c=='den' else 'cifra de cada año dividida por la población del Censo 2024')])
        for _,_,o in C:
            p=o['pob'].get(2024)
            if c=='den':o[c]={2024:round(p/o['sup'][2026],1)} if o.get('sup') and p else {}
            else:o[c]={y:round(v/p*k,1) for y,v in o.get(b,{}).items()} if p else {}
    out={'fecha':datetime.date.today().isoformat(),'fuente':'Biblioteca del Congreso Nacional, Reportes Comunales '+an,'url':'https://www.bcn.cl/siit/reportescomunales/comunas_v.html?anno='+an+'&idcom=','ind':J,'com':[[i,n,{c:[[y,(int(v) if float(v).is_integer() else v)] for y,v in sorted(z.items())] for c,z in o.items() if z}] for i,n,o in C]}
    (P/'inteligencia/historico/comunas.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':')))
    print(len(C),'comunas',len(J),'indicadores');
    for x in J:print('%-4s %-52s %s'%(x[0],x[2],[sum(1 for _,_,o in C if y in o.get(x[0],{})) for y in x[4]]))
if __name__=='__main__':main()
