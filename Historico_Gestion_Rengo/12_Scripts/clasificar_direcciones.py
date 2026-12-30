"""Direcciones equivalentes: el nombre histórico se conserva y se asocia a un código común."""
import re
from comun import norm
DIR={'ALCALDIA':('Alcaldía',6),'ADMIN':('Administración Municipal',6),'SECMUN':('Secretaría Municipal',6),'SECPLAN':('Secretaría Comunal de Planificación',4),'DAF':('Dirección de Administración y Finanzas',6),
'DIDECO':('Dirección de Desarrollo Comunitario',1),'DEL':('Desarrollo Económico Local',2),'DOM':('Dirección de Obras Municipales',4),'TRANSITO':('Tránsito y Transporte Público',4),'SEGURIDAD':('Seguridad Pública y Emergencias',5),
'ASEO':('Aseo, Ornato y Medio Ambiente',4),'SALUD':('Departamento de Salud',1),'DAEM':('Departamento de Educación',3),'JURIDICA':('Asesoría Jurídica',6),'CONTROL':('Dirección de Control',6),'INNOVACION':('Innovación, Calidad y Transparencia',6),'RRHH':('Recursos Humanos',6),'JPL':('Juzgado de Policía Local',6),'':('Sin dirección identificada',None)}
# (patrón sobre el texto sin tildes, eje, comienzo literal del objetivo del PLADECO)
TEMA=[(r'plan regulador|\bprc\b',4,'OE 4.1 Actualizar'),(r'ciclovia|bicicleta',4,'OE 4.3 Desarrollar red'),
(r'violencia (intrafamiliar|contra)|centro de la mujer',5,'OE 5.2'),(r'convivencia escolar|bullying',5,'OE 5.4 Mejorar'),(r'emergencia|bombero|desastre|gestion del riesgo|incendio|sismo|terremoto',5,'OE 5.5'),
(r'televigilancia|camaras? de|seguridad (publica|ciudadana)|patrull|alarmas? comunitaria|\bfnsp\b',5,'OE 5.3 Reducir robos violentos'),(r'\bsenda\b|drogas|alcohol\b|conace',1,'OE 1.5'),
(r'turis',1,'OE 1.1'),(r'patrimoni|cultur|bibliotec|museo|folclor|teatro',1,'OE 1.2 Fortalecer'),(r'deport|cancha|gimnasio|estadio|skate|piscina|futbol',1,'OE 1.4 Ampliar'),
(r'adultos? mayor|personas mayores|discapac|migrante|inclusi',1,'OE 1.4 Fortalecer'),(r'escuela|liceo|jardin infantil|salas? cuna|colegio|educacional',3,'OE 3.2'),(r'\bbecas?\b|preuniversitario|\bpsu\b|\bpaes\b',3,'OE 3.3'),
(r'emprend|fomento productivo|prodesal|microempres|feria|negocio|productiv',2,'OE 2.1'),(r'\bomil\b|capacitacion laboral|empleo|empleab|intermediacion laboral',2,'OE 2.2'),
(r'residuo|recicl|compost|arbol|esteriliz|medio ambiente|ambiental|punto limpio',4,'OE 4.6 Fortalecer'),(r'agua potable rural|\bapr\b|alcantarillado|\brural\b',4,'OE 4.3 Promover'),
(r'pavimen|vial\b|bache|calzada|puente|semaforo|demarcacion|resalto|vereda|acera|calle|camino|pasarela|refugio peatonal|ruta|\bcruce',4,'OE 4.1 Modernizar'),
(r'vivienda|quiero mi barrio|habitacional|campamento|subsidio ds|\bpppf\b',4,'OE 4.2 Impulsar'),(r'plaza|parque|areas? verdes?|sede|espacio publico|iluminacion|luminaria|alumbrado|multicancha|cementerio|equipamiento',4,'OE 4.2 Revitalizar'),
(r'transparencia|cuenta publica',6,'OE 6.6 Fortalecer'),(r'informatic|software|digital|data center|plataforma|fibra optica|wifi',6,'OE 6.3 Implementar'),(r'capacitacion de funcionarios|funcionarios municipales',6,'OE 6.2 Fortalecer')]
# correspondencias funcionales revisadas una a una, por indicador
FUN={'FIN':(6,'OE 6.6 Fortalecer'),'SEC':(4,None),'DEL_001':(2,'OE 2.2'),'DEL_002':(2,'OE 2.2'),'DEL_003':(2,'OE 2.2'),'DEL_004':(2,'OE 2.1'),'DEL_005':(2,'OE 2.2'),'DEL_006':(2,'OE 2.1'),'DEL_007':(1,'OE 1.1'),
'DID_013':(1,'OE 1.4 Fortalecer'),'DID_014':(1,'OE 1.4 Fortalecer'),'DID_015':(1,'OE 1.4 Fortalecer'),'DID_016':(5,'OE 5.1'),'DID_019':(3,'OE 3.3'),'DID_020':(4,'OE 4.2 Impulsar'),'DID_021':(1,'OE 1.4 Ampliar'),'DID_022':(1,'OE 1.2 Fortalecer'),'DID_023':(1,'OE 1.2 Fortalecer'),'DID_024':(1,'OE 1.2 Fortalecer'),
'TRA_003':(4,'OE 4.1 Modernizar'),'SEG_001':(5,'OE 5.3 Reducir robos violentos'),'SEG_002':(5,'OE 5.3 Reducir robos violentos'),'SEG_003':(5,'OE 5.3 Reducir robos violentos'),'SEG_004':(5,'OE 5.3 Reducir robos violentos'),'SEG_005':(5,'OE 5.5'),
'MA':(4,'OE 4.6 Fortalecer'),'MA_004':(4,'OE 4.2 Revitalizar'),'EDU_010':(3,'OE 3.2'),'RRHH':(6,'OE 6.2 Fortalecer'),'INN_001':(6,'OE 6.6 Fortalecer'),'INN_002':(6,'OE 6.6 Fortalecer'),'INN_003':(6,'OE 6.1 Implementar')}
def tema(t):
    t=norm(t)
    for r,e,o in TEMA:
        if re.search(r,t):return e,o
    return None
def funcional(c):
    return FUN.get(c) or FUN.get(c.split('_')[0]) if c else None
