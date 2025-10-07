#!/usr/bin/env python3
"""
Script completo para convertir PyGOLD de Python 2 a Python 3
"""

import os
import re

pygold_dir = os.path.join(os.path.dirname(__file__), 'pygold-0.9.1-sources', 'pygold')

# Obtener todos los archivos .py
archivos_py = []
for archivo in os.listdir(pygold_dir):
    if archivo.endswith('.py'):
        archivos_py.append(archivo)

def arreglar_raise(contenido):
    """Convierte raise Exception, 'msg' a raise Exception('msg')"""
    # raise ExceptionType, 'message' -> raise ExceptionType('message')
    contenido = re.sub(r"raise (\w+),\s*'([^']*)'", r"raise \1('\2')", contenido)
    contenido = re.sub(r'raise (\w+),\s*"([^"]*)"', r'raise \1("\2")', contenido)
    return contenido

def arreglar_file(contenido):
    """Convierte file() a open()"""
    contenido = contenido.replace("file(", "open(")
    return contenido

def arreglar_except(contenido):
    """Convierte except error: a except:"""
    contenido = re.sub(r'except error:\s*##', r'except: ##', contenido)
    return contenido

print("Arreglando código Python 2 -> Python 3 (Fase 2)...")
print("=" * 60)

for archivo in archivos_py:
    ruta = os.path.join(pygold_dir, archivo)
    
    print(f"\n📝 {archivo}")
    
    with open(ruta, 'r', encoding='utf-8', errors='ignore') as f:
        contenido = f.read()
    
    contenido_original = contenido
    contenido = arreglar_raise(contenido)
    contenido = arreglar_file(contenido)
    contenido = arreglar_except(contenido)
    
    if contenido != contenido_original:
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"  ✅ Modificado")
    else:
        print(f"  ℹ Sin cambios")

print("\n" + "=" * 60)
print("✅ Conversión completada")
