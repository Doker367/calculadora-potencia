#!/usr/bin/env python3
"""
Script para convertir todo el código de Python 2 a Python 3
"""

import os
import re

pygold_dir = os.path.join(os.path.dirname(__file__), 'pygold-0.9.1-sources', 'pygold')

archivos_py = [
    'Action.py',
    'ActionTable.py',
    'Graph.py',
    'Reduction.py',
    'Rule.py',
    'Symbol.py',
    'Token.py',
    'TokenStack.py',
]

def arreglar_backticks(contenido):
    """Convierte backticks ` de Python 2 a repr() de Python 3"""
    # Reemplazar `variable` con repr(variable)
    contenido = re.sub(r'`([^`]+)`', r'repr(\1)', contenido)
    return contenido

def arreglar_string_join(contenido):
    """Convierte string.join() de Python 2 a str.join() de Python 3"""
    # string.join(lista) -> ''.join(lista)
    contenido = re.sub(r'string\.join\(', r"''.join(", contenido)
    return contenido

print("Arreglando código Python 2 -> Python 3...")
print("=" * 60)

for archivo in archivos_py:
    ruta = os.path.join(pygold_dir, archivo)
    if not os.path.exists(ruta):
        continue
    
    print(f"\n📝 {archivo}")
    
    with open(ruta, 'r', encoding='utf-8', errors='ignore') as f:
        contenido = f.read()
    
    contenido_original = contenido
    contenido = arreglar_backticks(contenido)
    contenido = arreglar_string_join(contenido)
    
    if contenido != contenido_original:
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"  ✅ Modificado")
    else:
        print(f"  ℹ Sin cambios")

print("\n" + "=" * 60)
print("✅ Conversión completada")
