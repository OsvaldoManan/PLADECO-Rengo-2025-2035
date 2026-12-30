#!/usr/bin/env python3
"""Comprueba que cada PDF exista, abra, tenga las páginas registradas y conserve su huella SHA-256."""
import hashlib,sys,fitz
from comun import *
mal=0
for d in documentos():
    f=RAIZ/d['ruta_archivo'] if d.get('ruta_archivo') else None;e=[]
    if not f or not f.exists():e.append('no está')
    else:
        if hashlib.sha256(f.read_bytes()).hexdigest()!=d['hash_sha256']:e.append('la huella cambió')
        if fitz.open(f).page_count!=d['numero_paginas']:e.append('cambió el número de páginas')
    mal+=bool(e);print(f"{d['id_documento']:10} {'; '.join(e) or 'correcto'}")
print('Documentos con problemas:',mal);sys.exit(bool(mal))
