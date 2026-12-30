#!/usr/bin/env python3
"""Observatorio de convenios: reúne los nombres de cada institución y prepara convenios.json para el portal.
El nombre original siempre se conserva. Una coincidencia con un proyecto o programa se propone solo por su nombre y queda por revisar."""
import json,re,unicodedata,datetime,difflib,collections
from pathlib import Path
import clasificar as K, exportar_portal as X
R=K.R;J=json.loads((R/'07_Bases_de_Datos/intermedio.json').read_text());SAL=X.P/'inteligencia/historico' if hasattr(X,'P') else R.parent/'Portal_PLADECO/inteligencia/historico'
n=lambda s:re.sub(r'\s+',' ',re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',(s or '').lower().replace('’','').replace("'",'')).encode('ascii','ignore').decode())).strip()
TIPO=['Ministerio o servicio público','Gobierno Regional','Municipalidad','Universidad o centro de formación','Empresa o gremio','Fundación, corporación u otra organización','Organismo autónomo','Unidad municipal','Sin institución indicada']
# patrón sobre el nombre sin tildes → nombre que muestra el portal, tipo
REG=[(r'onemi y essbio','ONEMI y Essbio',0),(r'desarrollo social.*fosis','Ministerio de Desarrollo Social y FOSIS',0),(r'minvu y serviu','MINVU y SERVIU',0),(r'servicios de salud seremias','Varios servicios públicos',0),
(r'^(servicio (de )?salud( ohiggins)?)$',"Servicio de Salud O'Higgins",0),(r'gobierno regional|^gore',"Gobierno Regional de O'Higgins",1),(r'sernameg|^sernam$|servicio nacional de la mujer','SernamEG (antes SERNAM)',0),
(r'seremi.*desarrollo social','Seremi de Desarrollo Social y Familia',0),(r'ministerio de desarrollo social|mideplan','Ministerio de Desarrollo Social y Familia (antes MIDEPLAN)',0),(r'junaeb','JUNAEB',0),(r'fosis','FOSIS',0),(r'indap|prodesal','INDAP',0),(r'junji','JUNJI',0),(r'subdere','SUBDERE',0),
(r'senda|conace','SENDA (antes CONACE)',0),(r'sence|capacitacion y empleo|^omil$','SENCE',0),(r'ministerio del interior','Ministerio del Interior',0),(r'serviu|^secretaria ministerial de vivienda|seremi.*vivienda|vivienda y urbanismo','Ministerio de Vivienda y Urbanismo (Seremi y SERVIU)',0),
(r'prevencion del delito','Subsecretaría de Prevención del Delito',0),(r'mineduc|ministerio (de )?educacion','Ministerio de Educación',0),(r'direccion de educacion publica','Dirección de Educación Pública',0),(r'sename|nacional de menores|proteccion especializada','Servicio de Protección Especializada (antes SENAME)',0),
(r'contraloria','Contraloría General de la República',6),(r'consejo para la transparencia','Consejo para la Transparencia',6),(r'servicio electoral','Servicio Electoral',6),(r'sernac','SERNAC',0),(r'carabineros','Carabineros de Chile',0),(r'banco ?estado','BancoEstado',4),
(r'transportes|seremitt','Seremi de Transportes y Telecomunicaciones',0),(r'prevision social','Instituto de Previsión Social',0),(r'^sii$|impuestos internos','Servicio de Impuestos Internos',0),(r'^ind$|nacional de deportes','Instituto Nacional de Deportes',0),(r'essbio','Essbio',4),
(r'minsal|ministerio de salud','Ministerio de Salud',0),(r'universidad de ohiggins',"Universidad de O'Higgins",3),(r'universidad de santiago','Universidad de Santiago de Chile',3),(r'inacap','INACAP',3),(r'universidad','',3),(r'guaymallen','Municipalidad de Guaymallén (Argentina)',2),(r'jandira','Municipio de Jandira (Brasil)',2),(r'municipalidad|municipio','',2),
(r'pacifico','Mundo Pacífico',4),(r'teck','Teck',4),(r'cugat|galilea|modular|scanner|colectivos|chilena de seguridad','',4),(r'delegacion|compras y contratacion|extranjeria|bienes nacionales|justicia|conama|conadi|senadis|senama|bibliotecas|biblioredes|cultura y las artes|hospital','',0),(r'^departamento de salud$','',7),(r'fundacion|corporacion|agencia|^cic$','',5),(r'^$|no indicado','Sin institución indicada',8)]
def inst(s):
    q=n(s)
    for p,m,t in REG:
        if re.search(p,q):return (m or s.strip()),t
    return s.strip(),5
def main():
    N=[];T={};V=collections.defaultdict(set);L=[];IX={d['id_documento']:i for i,d in enumerate(X.DOC)}
    py=[(n(p['nombre']),p['id_proyecto'][-8:]) for p in J['proy']];pg=[(n(p['programa']),p['id_programa'][-8:]) for p in J['prog']]
    def par(m,Q):
        a=n(m);w=set(a.split());b=None
        for q,i in Q:
            if len(w&set(q.split()))<3:continue
            r=difflib.SequenceMatcher(None,a,q).ratio()
            if r>=.86 and (not b or r>b[0]):b=(r,i)
        return b[1] if b else ''
    for c in sorted(J['conv'],key=lambda c:(-c['anio'],n(c['materia']))):
        i,t=inst(c['institucion'] or '')
        if i not in T:T[i]=t;N.append(i)
        V[i].add((c['institucion'] or '').strip());f=c['fragmento_respaldo'] or ''
        fe=re.search(r'\b(\d{2}),(\d{2}),(\d{2})\b',f);fe='20%s-%s-%s'%(fe[3],fe[2],fe[1]) if fe and '| CONVENIO' in f.upper() and int(fe[2])<13 else ''
        L.append([c['id_convenio'][-8:],c['anio'],c['materia'],c['institucion'] or '',N.index(i),c['monto_clp'] if c['monto_clp'] is None else int(c['monto_clp']),IX[c['id_documento']],c['pagina_pdf'],fe,f[:260],par(c['materia'],py),par(c['materia'],pg)])
    for x in L:
        assert not re.search(r'\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b',x[9]),x
    J2={'fecha':datetime.date.today().isoformat(),'tipos':TIPO,'inst':[[i,T[i],sorted(v for v in V[i] if v)] for i in N],'conv':L}
    (SAL/'convenios.json').write_text(json.dumps(J2,ensure_ascii=False,separators=(',',':')))
    print(len(L),'convenios',len(N),'instituciones; antes',len({(c['institucion'] or '').strip() for c in J['conv']}),'nombres. Con monto',sum(1 for x in L if x[5]),'con fecha',sum(1 for x in L if x[8]),'con proyecto parecido',sum(1 for x in L if x[10]),'programa',sum(1 for x in L if x[11]))
    print(collections.Counter(TIPO[T[N[x[4]]]] for x in L));print([i for i in N if T[i]==5])
if __name__=='__main__':main()
