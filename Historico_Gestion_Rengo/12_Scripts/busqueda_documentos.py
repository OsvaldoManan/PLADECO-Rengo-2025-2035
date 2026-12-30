#!/usr/bin/env python3
"""Registro de la búsqueda de cuentas públicas que faltan. Cada fila se escribe a mano después de buscar.
Genera busqueda.json para el portal y Registro_Busqueda.csv. No descarga nada."""
import json,csv,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=os.path.join(os.path.dirname(B),'Portal_PLADECO','inteligencia','historico')
F='2026-12-30';W='https://web.archive.org/web/';M='https://municipalidadrengo.cl/municipalidad/cuenta-publica'
CAT={'pub':'Público','int':'Disponible solo internamente','aut':'Pendiente de autorización','cop':'Copia de trabajo','sin':'Versión sin confirmar','fal':'No encontrado'}
# documento, gestión, categoría, situación, qué falta para resolverlo
D=[
['Cuenta pública 2006',2006,'fal','La página municipal de 2009 la ofrecía, pero el archivo no quedó guardado.','Pedirla a la Secretaría Municipal.'],
['Cuenta pública 2008',2008,'fal','No está en la página municipal ni en el sitio archivado.','Pedirla a la Secretaría Municipal o buscarla en las actas del Concejo de abril de 2009.'],
['Cuenta pública 2009',2009,'fal','No está en la página municipal ni en el sitio archivado.','Pedirla a la Secretaría Municipal o buscarla en las actas del Concejo de abril de 2010.'],
['Cuenta pública 2012, completa y resumen',2012,'fal','No está publicada. La página municipal pasa de 2011 a 2013. Hay datos de 2012 en cuentas posteriores.','Pedirla a la Secretaría Municipal.'],
['Resumen 2020',2020,'fal','La página municipal lo declara pendiente de recuperación.','Que la Municipalidad lo recupere.'],
['Resumen 2025',2025,'fal','La página municipal solo ofrece el informe completo.','Confirmar si existe.'],
['Anexos de la cuenta 2011',2011,'fal','La página 201 de la cuenta los anuncia, pero no vienen en el archivo.','Pedirlos a la Secretaría Municipal.'],
['Balances de la cuenta 2010, páginas 125 a 132',2010,'sin','Están en el archivo publicado, pero no se alcanzan a leer.','Un escaneo nuevo de esas páginas.'],
['Cuenta completa 2023',2023,'sin','Se usó la copia del equipo PLADECO. El sitio municipal la publicó el 26-04-2024 en una carpeta que hoy no existe. El PDF no quedó archivado.','Que la Municipalidad confirme que la copia es la versión presentada.'],
['Cuenta completa 2024',2024,'sin','Se usó el archivo municipal guardado por Internet Archive el 19-03-2026. Hoy no está publicada.','Que la Municipalidad la vuelva a publicar.'],
['Cuenta 2024, versión de trabajo',2024,'cop','Copia del equipo PLADECO, casi igual a la final. No aporta cifras a la base.','Nada. Se conserva solo para comparar.'],
['Educación 2021, 2022 y 2023, informes completos',2023,'aut','El equipo municipal los entregó. No se encontraron publicados.','Que el Departamento de Educación autorice publicarlos.'],
['Educación 2023 y 2024, resúmenes',2024,'aut','El equipo municipal los entregó. No se encontraron publicados.','Que el Departamento de Educación autorice publicarlos.'],
]
# dónde, qué se buscó, resultado, enlace
L=[
['Página municipal de cuentas públicas','Todos los años','Ofrece las completas de 2010, 2011 y 2013 a 2022, y la de 2025. Declara pendientes las completas de 2023 y 2024 y el resumen de 2020.',M,1],
['Sitio municipal archivado, índice de documentos PDF','Nombres con «cuenta», «gestión» y «resumen»','297 archivos revisados. Ninguno corresponde a 2008, 2009 ni 2012.',W+'2026*/municipalidadrengo.cl*',0],
['Sitio municipal archivado, página de transparencia de 2009','Cuentas de 2006 a 2009','Ofrecía las de 2006 y 2007. El archivo de 2006 no quedó guardado.',W+'20090901034130/http://www.municipalidadrengo.cl:80/transparencia/cuentapublica.html',0],
['Sitio municipal archivado, carpeta cuenta-publica','2012, 2023 y 2024','Muestra las carpetas gestion2023, del 26-04-2024, y cuentapublica2024.zip. No aparece 2012.',W+'20260319184801/http://municipalidadrengo.cl/cuenta-publica/?C=M;O=A',1],
['Sitio municipal archivado, visor de la cuenta 2023','PDF de la gestión 2023','Quedó guardado el visor, pero no el PDF.',W+'20240427160552/https://municipalidadrengo.cl/cuenta-publica/gestion2023/',0],
['Direcciones probables con el mismo formato que la de 2007','2008, 2009 y 2012','Ninguna existe en el archivo.','',0],
['Buscador web','«Rengo cuenta pública» 2008, 2009, 2012, 2020 y 2025; PADEM 2023 y 2024','Solo aparecen cuentas de otras comunas y fichas estadísticas de Rengo.','',0],
]
j={'fecha':F,'cat':CAT,'docs':D,'log':L}
for r in (os.path.join(B,'13_Documentos_Pendientes'),P,os.path.join(B,'14_Exportaciones_Portal')):json.dump(j,open(os.path.join(r,'busqueda.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
with open(os.path.join(B,'13_Documentos_Pendientes','Registro_Busqueda.csv'),'w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Fecha','Dónde','Qué se buscó','Resultado','Enlace','Éxito']);[w.writerow([F,*x[:4],'Sí' if x[4] else 'No']) for x in L]
print(len(D),'documentos,',len(L),'búsquedas')
