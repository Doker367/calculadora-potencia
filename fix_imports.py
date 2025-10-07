#!/usr/bin/env python3
"""
Script para arreglar las importaciones de Python 2 a Python 3 en pygold
"""

import os
import re

# Directorio de pygold
pygold_dir = os.path.join(os.path.dirname(__file__), 'pygold-0.9.1-sources', 'pygold')

# Lista de archivos Python en el directorio
archivos_py = [
    'Action.py',
    'ActionTable.py',
    'ContainerProxy.py',
    'Graph.py',
    'Parser.py',
    'Reduction.py',
    'Rule.py',
    'Symbol.py',
    'Token.py',
    'TokenStack.py',
    'GrammarReader.py',
    'LookAheadReader.py',
]

# Módulos internos de pygold que necesitan importaciones relativas
modulos_internos = {
    'Action', 'ActionTable', 'Consts', 'ContainerProxy', 'EnumHelper',
    'GrammarReader', 'Graph', 'LookAheadReader', 'Parser', 'Reduction',
    'Rule', 'Symbol', 'Token', 'TokenStack'
}

def arreglar_importaciones(contenido):
    """Convierte importaciones absolutas a relativas"""
    lineas = contenido.split('\n')
    lineas_nuevas = []
    
    for linea in lineas:
        linea_original = linea
        
        # Buscar: from ModuloInterno import ...
        match = re.match(r'^from ([A-Z]\w+) import (.+)$', linea)
        if match:
            modulo = match.group(1)
            resto = match.group(2)
            if modulo in modulos_internos:
                linea = f'from .{modulo} import {resto}'
                print(f"  ✓ {linea_original.strip()} -> {linea.strip()}")
        
        lineas_nuevas.append(linea)
    
    return '\n'.join(lineas_nuevas)

print("Arreglando importaciones en PyGOLD...")
print("=" * 60)

archivos_modificados = 0

for archivo in archivos_py:
    ruta = os.path.join(pygold_dir, archivo)
    if not os.path.exists(ruta):
        print(f"⚠ {archivo} no encontrado")
        continue
    
    print(f"\n📝 Procesando {archivo}...")
    
    with open(ruta, 'r', encoding='utf-8', errors='ignore') as f:
        contenido_original = f.read()
    
    contenido_nuevo = arreglar_importaciones(contenido_original)
    
    if contenido_nuevo != contenido_original:
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido_nuevo)
        archivos_modificados += 1
        print(f"  ✅ Guardado")
    else:
        print(f"  ℹ Sin cambios")

print("\n" + "=" * 60)
print(f"✅ Proceso completado: {archivos_modificados} archivos modificados")
