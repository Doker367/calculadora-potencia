#!/usr/bin/env python3
"""
Calculadora PyGOLD - Interfaz Mejorada en Terminal
Con colores, diseño mejorado y manejo de historial
"""

import sys
import os

# Agregar pygold al path
pygold_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9.1-sources')
sys.path.insert(0, pygold_path)

# Cambiar al directorio del demo
demo_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9-demo', 'demo')
sys.path.insert(0, demo_path)
os.chdir(demo_path)

import pygold
from simplecalculator import *

# Códigos de color ANSI
class Color:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

class CalculadoraPyGOLD:
    def __init__(self):
        self.parser = None
        self.historial = []
        self.input_text = ''
        self.inicializar_parser()
    
    def inicializar_parser(self):
        """Inicializa el parser de PyGOLD"""
        try:
            self.parser = pygold.Parser('simplecalculator.cgt', 'utf-8')
            self.parser.onToken = self.on_token
            self.parser.onReduction = self.on_reduction
        except Exception as e:
            print(f"{Color.RED}✗ Error al inicializar parser: {e}{Color.END}")
            sys.exit(1)
    
    def on_token(self, parser, token):
        """Callback para procesar tokens"""
        self.input_text += token.data
        if token.index == SYMBOL_NUMBER:
            token.data = float(token.data)
    
    def on_reduction(self, parser, reduction, tokens):
        """Callback para procesar reducciones"""
        rule = reduction.data.rule.index
        
        try:
            if rule == RULE_EXPRESSION_ADD_PLUS:
                reduction.data = tokens[0].data + tokens[2].data
            elif rule == RULE_EXPRESSION_ADD_MINUS:
                reduction.data = tokens[0].data - tokens[2].data
            elif rule == RULE_EXPRESSION_MUL_TIMES:
                reduction.data = tokens[0].data * tokens[2].data
            elif rule == RULE_EXPRESSION_MUL_DIV:
                if tokens[2].data == 0:
                    raise ValueError("División por cero")
                reduction.data = tokens[0].data / tokens[2].data
            elif rule == RULE_EXPRESSION_POW_CARET:
                reduction.data = tokens[0].data ** tokens[2].data
            elif rule == RULE_EXPRESSION_NEG_MINUS:
                reduction.data = -tokens[1].data
            elif rule == RULE_R_VALUE_LPARAN_RPARAN:
                reduction.data = tokens[1].data
            else:
                if len(tokens) > 0 and hasattr(tokens[0], 'data'):
                    reduction.data = tokens[0].data
        except Exception as e:
            raise ValueError(f"Error en evaluación: {e}")
    
    def evaluar(self, expresion):
        """Evalúa una expresión"""
        try:
            self.input_text = ''
            self.parser.openText(expresion)
            resultado = self.parser.parse()
            self.parser.close()
            return resultado
        except Exception as e:
            raise ValueError(f"Error: {e}")
    
    def mostrar_titulo(self):
        """Muestra el título de la aplicación"""
        os.system('clear' if os.name != 'nt' else 'cls')
        print(f"\n{Color.CYAN}{Color.BOLD}{'='*70}{Color.END}")
        print(f"{Color.GREEN}{Color.BOLD}{'  🚀 CALCULADORA PYGOLD - Motor de Parsing LALR(1)  ':^70}{Color.END}")
        print(f"{Color.CYAN}{Color.BOLD}{'='*70}{Color.END}\n")
    
    def mostrar_ayuda(self):
        """Muestra la ayuda"""
        print(f"{Color.YELLOW}{Color.BOLD}📚 OPERADORES SOPORTADOS:{Color.END}")
        print(f"  {Color.CYAN}+{Color.END}  Suma              Ej: 2 + 3")
        print(f"  {Color.CYAN}-{Color.END}  Resta             Ej: 10 - 4")
        print(f"  {Color.CYAN}*{Color.END}  Multiplicación    Ej: 5 * 6")
        print(f"  {Color.CYAN}/{Color.END}  División          Ej: 20 / 4")
        print(f"  {Color.CYAN}^{Color.END}  Potencia          Ej: 2 ^ 3")
        print(f"  {Color.CYAN}( ){Color.END} Paréntesis        Ej: (2 + 3) * 4")
        print(f"  {Color.CYAN}-{Color.END}  Negación          Ej: -5 + 3")
        print()
        print(f"{Color.YELLOW}{Color.BOLD}⌨️  COMANDOS:{Color.END}")
        print(f"  {Color.GREEN}ayuda{Color.END}      Muestra esta ayuda")
        print(f"  {Color.GREEN}ejemplos{Color.END}   Muestra ejemplos")
        print(f"  {Color.GREEN}historial{Color.END}  Muestra el historial")
        print(f"  {Color.GREEN}limpiar{Color.END}    Limpia el historial")
        print(f"  {Color.GREEN}salir{Color.END}      Salir del programa")
        print()
    
    def mostrar_ejemplos(self):
        """Muestra ejemplos"""
        print(f"\n{Color.YELLOW}{Color.BOLD}💡 EJEMPLOS:{Color.END}")
        ejemplos = [
            ('2 + 3', '5.0'),
            ('10 - 4', '6.0'),
            ('5 * 6', '30.0'),
            ('20 / 4', '5.0'),
            ('2 + 3 * 4', '14.0'),
            ('(2 + 3) * 4', '20.0'),
            ('2 ^ 3', '8.0'),
            ('-5 + 3', '-2.0'),
            ('(10 + 5) / (3 - 1)', '7.5'),
        ]
        
        for expr, result in ejemplos:
            print(f"  {Color.CYAN}{expr:20}{Color.END} = {Color.GREEN}{result}{Color.END}")
        print()
    
    def mostrar_historial(self):
        """Muestra el historial"""
        if not self.historial:
            print(f"\n{Color.YELLOW}📋 El historial está vacío{Color.END}\n")
            return
        
        print(f"\n{Color.YELLOW}{Color.BOLD}📋 HISTORIAL:{Color.END}")
        for i, (expr, result, exito) in enumerate(reversed(self.historial[-10:]), 1):
            if exito:
                print(f"  {Color.CYAN}{i:2}. {expr:25}{Color.END} = {Color.GREEN}{result}{Color.END}")
            else:
                print(f"  {Color.CYAN}{i:2}. {expr:25}{Color.END} = {Color.RED}ERROR{Color.END}")
        print()
    
    def limpiar_historial(self):
        """Limpia el historial"""
        self.historial.clear()
        print(f"\n{Color.GREEN}✓ Historial limpiado{Color.END}\n")
    
    def ejecutar(self):
        """Loop principal"""
        self.mostrar_titulo()
        print(f"{Color.GREEN}✓ Parser inicializado correctamente{Color.END}")
        print(f"{Color.CYAN}💡 Escribe 'ayuda' para ver los comandos disponibles{Color.END}\n")
        
        while True:
            try:
                # Mostrar prompt
                expresion = input(f"{Color.BOLD}{Color.BLUE}➜{Color.END} ").strip()
                
                if not expresion:
                    continue
                
                # Comandos especiales
                if expresion.lower() in ['salir', 'exit', 'quit', 'q']:
                    print(f"\n{Color.CYAN}👋 ¡Hasta luego!{Color.END}\n")
                    break
                
                elif expresion.lower() in ['ayuda', 'help', 'h', '?']:
                    self.mostrar_ayuda()
                    continue
                
                elif expresion.lower() in ['ejemplos', 'examples']:
                    self.mostrar_ejemplos()
                    continue
                
                elif expresion.lower() in ['historial', 'history']:
                    self.mostrar_historial()
                    continue
                
                elif expresion.lower() in ['limpiar', 'clear', 'cls']:
                    self.mostrar_titulo()
                    self.limpiar_historial()
                    continue
                
                # Evaluar expresión
                try:
                    resultado = self.evaluar(expresion)
                    print(f"{Color.GREEN}{Color.BOLD}  ✓ {resultado}{Color.END}\n")
                    self.historial.append((expresion, resultado, True))
                except Exception as e:
                    print(f"{Color.RED}{Color.BOLD}  ✗ {str(e)}{Color.END}\n")
                    self.historial.append((expresion, str(e), False))
                
            except KeyboardInterrupt:
                print(f"\n\n{Color.CYAN}👋 ¡Hasta luego!{Color.END}\n")
                break
            except EOFError:
                print(f"\n\n{Color.CYAN}👋 ¡Hasta luego!{Color.END}\n")
                break

def main():
    calculadora = CalculadoraPyGOLD()
    calculadora.ejecutar()

if __name__ == '__main__':
    main()
