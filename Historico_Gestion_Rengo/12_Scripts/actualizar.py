#!/usr/bin/env python3
"""Ejecuta el archivo histórico de principio a fin. Uso: python3 actualizar.py [--sin-descarga] [--desde PASO]
Se detiene en el primer error. No publica nada: el portal se publica aparte y con autorización."""
import subprocess,sys,time
from pathlib import Path
P=['descargar_cuentas.py','verificar_documentos.py','procesar_ocr.py','extraer_tablas.py','preparar_lectura.py','validar_registros.py --todos','generar_base_maestra.py','elegir_series.py','generar_base_maestra.py','validar_datos.py','exportar_excel.py','generar_informe_calidad.py','exportar_portal.py','convenios.py','consistencia.py','panel.py','validacion.py exportar','busqueda_documentos.py','cruce_territorial.py','comprobar_paginas.py','paquetes.py']
a=sys.argv[1:];d=a[a.index('--desde')+1] if '--desde' in a else None
if d:P=P[next(i for i,x in enumerate(P) if x.startswith(d)):]
elif '--sin-descarga' in a:P=P[1:]
for x in P:
    t=time.time();print('→',x,flush=True);r=subprocess.run([sys.executable,*x.split()],cwd=Path(__file__).parent)
    if r.returncode:sys.exit(f'Se detuvo en {x}. Corrija el problema y siga con: python3 actualizar.py --desde {x.split()[0]}')
    print(f'  listo en {time.time()-t:.0f} s',flush=True)
