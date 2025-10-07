#!/usr/bin/env python3
"""
Demo simple de PyGOLD - Calculadora
Este script funciona sin necesidad de instalar pygold
"""

import sys
import os

# Agregar pygold al path
pygold_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9.1-sources')
sys.path.insert(0, pygold_path)

# Cambiar al directorio del demo donde están los archivos .cgt
demo_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9-demo', 'demo')
os.chdir(demo_path)

# Agregar el directorio demo al path para importar simplecalculator
sys.path.insert(0, demo_path)

print("="*60)
print("DEMO PyGOLD - Parser de Calculadora")
print("="*60)
print()

try:
    # Intentar importar pygold
    import pygold
    from simplecalculator import *
    
    print("✓ Módulos cargados correctamente")
    print()
    
    # Variables globales
    input_text = ''
    
    def onToken(parser, token):
        """Callback para procesar tokens"""
        global input_text
        input_text += token.data
        
        if token.index == SYMBOL_NUMBER:
            token.data = float(token.data)
    
    def onReduction(parser, reduction, tokens):
        """Callback para procesar reducciones (aplicación de reglas)"""
        rule = reduction.data.rule.index
        
        # Suma
        if rule == RULE_EXPRESSION_ADD_PLUS:
            reduction.data = tokens[0].data + tokens[2].data
        
        # Resta
        elif rule == RULE_EXPRESSION_ADD_MINUS:
            reduction.data = tokens[0].data - tokens[2].data
        
        # Multiplicación
        elif rule == RULE_EXPRESSION_MUL_TIMES:
            reduction.data = tokens[0].data * tokens[2].data
        
        # División
        elif rule == RULE_EXPRESSION_MUL_DIV:
            reduction.data = tokens[0].data / tokens[2].data
        
        # Potencia
        elif rule == RULE_EXPRESSION_POW_CARET:
            reduction.data = tokens[0].data ** tokens[2].data
        
        # Negación
        elif rule == RULE_EXPRESSION_NEG_MINUS:
            reduction.data = -tokens[1].data
        
        # Paréntesis
        elif rule == RULE_R_VALUE_LPARAN_RPARAN:
            reduction.data = tokens[1].data
        
        # Reglas transparentes (pasan el valor)
        else:
            if len(tokens) > 0 and hasattr(tokens[0], 'data'):
                reduction.data = tokens[0].data
    
    # Crear el parser
    print("Intentando cargar la gramática...")
    p = pygold.Parser('simplecalculator.cgt', 'utf-8')
    
    # Asignar los callbacks
    p.onToken = onToken
    p.onReduction = onReduction
    
    print("✓ Parser creado correctamente")
    print()
    
    # Ejemplos de expresiones
    ejemplos = [
        '2 + 3',
        '10 - 4',
        '5 * 6',
        '20 / 4',
        '2 + 3 * 4',
        '(2 + 3) * 4',
        '2 ^ 3',
        '-5 + 3',
    ]
    
    print("Evaluando expresiones:")
    print("-" * 60)
    
    for expresion in ejemplos:
        try:
            input_text = ''
            p.openText(expresion)
            resultado = p.parse()
            p.close()
            print(f"{expresion:20} = {resultado}")
        except Exception as e:
            print(f"{expresion:20} = ERROR: {e}")
    
    print()
    print("=" * 60)
    print("¿Quieres probar tus propias expresiones?")
    print("Escribe 'salir' para terminar")
    print("=" * 60)
    print()
    
    while True:
        try:
            expresion = input("Expresión: ").strip()
            if expresion.lower() in ['salir', 'exit', 'quit', 'q']:
                break
            if not expresion:
                continue
            
            input_text = ''
            p.openText(expresion)
            resultado = p.parse()
            p.close()
            print(f"  Resultado: {resultado}")
            print()
            
        except KeyboardInterrupt:
            print("\n\n¡Adiós!")
            break
        except Exception as e:
            print(f"  ERROR: {e}")
            print()

except ImportError as e:
    print(f"✗ Error al importar módulos: {e}")
    print()
    print("El problema es que pygold usa importaciones de Python 2.")
    print("Necesitas actualizar las importaciones en los archivos .py")
    sys.exit(1)
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
