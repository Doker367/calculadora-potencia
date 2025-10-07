#!/usr/bin/env python3
"""
Calculadora PyGOLD - Interfaz Gráfica en Terminal (TUI)
Simula una calculadora gráfica usando caracteres ASCII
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

# Códigos de color
class Color:
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_BLUE = '\033[44m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

class CalculadoraTUI:
    def __init__(self):
        self.parser = None
        self.display = "0"
        self.historial = []
        self.inicializar_parser()
    
    def inicializar_parser(self):
        self.parser = pygold.Parser('simplecalculator.cgt', 'utf-8')
        self.parser.onToken = self.on_token
        self.parser.onReduction = self.on_reduction
        self.input_text = ''
    
    def on_token(self, parser, token):
        self.input_text += token.data
        if token.index == SYMBOL_NUMBER:
            token.data = float(token.data)
    
    def on_reduction(self, parser, reduction, tokens):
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
            raise ValueError(f"Error: {e}")
    
    def limpiar_pantalla(self):
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def dibujar_calculadora(self, expresion_actual=""):
        self.limpiar_pantalla()
        
        # Marco superior
        print(f"\n{Color.BRIGHT_CYAN}{'╔' + '═' * 58 + '╗'}{Color.RESET}")
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET}{Color.BRIGHT_WHITE}{Color.BOLD}{'  🚀 CALCULADORA PYGOLD - Interfaz Gráfica  ':^58}{Color.RESET}{Color.BRIGHT_CYAN}║{Color.RESET}")
        print(f"{Color.BRIGHT_CYAN}╠{'═' * 58}╣{Color.RESET}")
        
        # Display - Expresión
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {Color.YELLOW}Expresión:{Color.RESET}{' ' * 47}{Color.BRIGHT_CYAN}║{Color.RESET}")
        expr_display = expresion_actual if expresion_actual else ""
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {Color.BG_BLACK}{Color.BRIGHT_WHITE} {expr_display:<54} {Color.RESET}{Color.BRIGHT_CYAN}║{Color.RESET}")
        
        # Display - Resultado
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {Color.YELLOW}Resultado:{Color.RESET}{' ' * 47}{Color.BRIGHT_CYAN}║{Color.RESET}")
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {Color.BG_BLACK}{Color.BRIGHT_GREEN}{Color.BOLD} {self.display:>54} {Color.RESET}{Color.BRIGHT_CYAN}║{Color.RESET}")
        
        print(f"{Color.BRIGHT_CYAN}╠{'═' * 58}╣{Color.RESET}")
        
        # Botones
        botones = [
            [('7', 'num'), ('8', 'num'), ('9', 'num'), ('/', 'op'), ('C', 'clear')],
            [('4', 'num'), ('5', 'num'), ('6', 'num'), ('*', 'op'), ('(', 'op')],
            [('1', 'num'), ('2', 'num'), ('3', 'num'), ('-', 'op'), (')', 'op')],
            [('0', 'num'), ('.', 'num'), ('^', 'op'), ('+', 'op'), ('=', 'eq')]
        ]
        
        for fila in botones:
            linea = f"{Color.BRIGHT_CYAN}║{Color.RESET} "
            for btn, tipo in fila:
                if tipo == 'num':
                    linea += f"{Color.BG_WHITE}{Color.BLACK}{Color.BOLD}  {btn}  {Color.RESET} "
                elif tipo == 'op':
                    linea += f"{Color.BG_BLUE}{Color.WHITE}{Color.BOLD}  {btn}  {Color.RESET} "
                elif tipo == 'clear':
                    linea += f"{Color.BG_RED}{Color.WHITE}{Color.BOLD}  {btn}  {Color.RESET} "
                elif tipo == 'eq':
                    linea += f"{Color.BG_GREEN}{Color.WHITE}{Color.BOLD}  {btn}  {Color.RESET} "
            linea += f"{Color.BRIGHT_CYAN}║{Color.RESET}"
            print(linea)
        
        print(f"{Color.BRIGHT_CYAN}╠{'═' * 58}╣{Color.RESET}")
        
        # Historial
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {Color.YELLOW}{Color.BOLD}📋 Historial:{Color.RESET}{' ' * 44}{Color.BRIGHT_CYAN}║{Color.RESET}")
        
        if self.historial:
            for item in self.historial[-3:]:  # Últimos 3
                expr, result, exito = item
                if exito:
                    hist_text = f"{expr} = {result}"
                else:
                    hist_text = f"{expr} = ERROR"
                
                color = Color.BRIGHT_GREEN if exito else Color.BRIGHT_RED
                print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {color}{hist_text:<56}{Color.RESET}{Color.BRIGHT_CYAN}║{Color.RESET}")
        else:
            print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {Color.BRIGHT_BLACK}(vacío){' ' * 49}{Color.RESET}{Color.BRIGHT_CYAN}║{Color.RESET}")
        
        # Rellenar líneas vacías si hay menos de 3 items
        for _ in range(3 - len(self.historial[-3:] if self.historial else [])):
            print(f"{Color.BRIGHT_CYAN}║{Color.RESET}{' ' * 56}{Color.BRIGHT_CYAN}║{Color.RESET}")
        
        print(f"{Color.BRIGHT_CYAN}╠{'═' * 58}╣{Color.RESET}")
        
        # Instrucciones
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET} {Color.BRIGHT_YELLOW}💡 Instrucciones:{Color.RESET}{' ' * 41}{Color.BRIGHT_CYAN}║{Color.RESET}")
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET}   • Escribe tu expresión y presiona ENTER{' ' * 16}{Color.BRIGHT_CYAN}║{Color.RESET}")
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET}   • Usa números y operadores: + - * / ^ ( ){' ' * 14}{Color.BRIGHT_CYAN}║{Color.RESET}")
        print(f"{Color.BRIGHT_CYAN}║{Color.RESET}   • Comandos: 'ayuda', 'historial', 'salir'{' ' * 15}{Color.BRIGHT_CYAN}║{Color.RESET}")
        print(f"{Color.BRIGHT_CYAN}╚{'═' * 58}╝{Color.RESET}\n")
    
    def evaluar(self, expresion):
        try:
            self.input_text = ''
            self.parser.openText(expresion)
            resultado = self.parser.parse()
            self.parser.close()
            return resultado, None
        except Exception as e:
            return None, str(e)
    
    def ejecutar(self):
        expresion_actual = ""
        
        while True:
            self.dibujar_calculadora(expresion_actual)
            
            try:
                entrada = input(f"{Color.BRIGHT_BLUE}{Color.BOLD}➜ {Color.RESET}").strip()
                
                if not entrada:
                    expresion_actual = ""
                    continue
                
                # Comandos especiales
                if entrada.lower() in ['salir', 'exit', 'quit', 'q']:
                    self.limpiar_pantalla()
                    print(f"\n{Color.BRIGHT_CYAN}👋 ¡Gracias por usar Calculadora PyGOLD!{Color.RESET}\n")
                    break
                
                elif entrada.lower() in ['ayuda', 'help', '?']:
                    self.limpiar_pantalla()
                    print(f"\n{Color.BRIGHT_YELLOW}{Color.BOLD}📚 AYUDA - CALCULADORA PYGOLD{Color.RESET}\n")
                    print(f"{Color.CYAN}Operadores disponibles:{Color.RESET}")
                    print(f"  {Color.BRIGHT_WHITE}+{Color.RESET}  Suma            Ej: 2 + 3")
                    print(f"  {Color.BRIGHT_WHITE}-{Color.RESET}  Resta           Ej: 10 - 4")
                    print(f"  {Color.BRIGHT_WHITE}*{Color.RESET}  Multiplicación  Ej: 5 * 6")
                    print(f"  {Color.BRIGHT_WHITE}/{Color.RESET}  División        Ej: 20 / 4")
                    print(f"  {Color.BRIGHT_WHITE}^{Color.RESET}  Potencia        Ej: 2 ^ 3")
                    print(f"  {Color.BRIGHT_WHITE}( ){Color.RESET} Paréntesis      Ej: (2+3)*4")
                    print(f"\n{Color.CYAN}Comandos:{Color.RESET}")
                    print(f"  ayuda      - Muestra esta ayuda")
                    print(f"  historial  - Muestra historial completo")
                    print(f"  limpiar    - Limpia el historial")
                    print(f"  salir      - Salir del programa")
                    input(f"\n{Color.BRIGHT_BLACK}Presiona ENTER para continuar...{Color.RESET}")
                    expresion_actual = ""
                    continue
                
                elif entrada.lower() in ['historial', 'history']:
                    self.limpiar_pantalla()
                    print(f"\n{Color.BRIGHT_YELLOW}{Color.BOLD}📋 HISTORIAL COMPLETO{Color.RESET}\n")
                    if self.historial:
                        for i, (expr, result, exito) in enumerate(self.historial, 1):
                            if exito:
                                print(f"{Color.CYAN}{i:2}.{Color.RESET} {expr:30} = {Color.BRIGHT_GREEN}{result}{Color.RESET}")
                            else:
                                print(f"{Color.CYAN}{i:2}.{Color.RESET} {expr:30} = {Color.BRIGHT_RED}ERROR{Color.RESET}")
                    else:
                        print(f"{Color.BRIGHT_BLACK}(vacío){Color.RESET}")
                    input(f"\n{Color.BRIGHT_BLACK}Presiona ENTER para continuar...{Color.RESET}")
                    expresion_actual = ""
                    continue
                
                elif entrada.lower() in ['limpiar', 'clear']:
                    self.historial.clear()
                    self.display = "0"
                    expresion_actual = ""
                    continue
                
                # Evaluar expresión
                expresion_actual = entrada
                resultado, error = self.evaluar(entrada)
                
                if error:
                    self.display = "ERROR"
                    self.historial.append((entrada, error, False))
                else:
                    self.display = str(resultado)
                    self.historial.append((entrada, resultado, True))
                
                expresion_actual = ""
                
            except KeyboardInterrupt:
                self.limpiar_pantalla()
                print(f"\n{Color.BRIGHT_CYAN}👋 ¡Gracias por usar Calculadora PyGOLD!{Color.RESET}\n")
                break
            except EOFError:
                self.limpiar_pantalla()
                print(f"\n{Color.BRIGHT_CYAN}👋 ¡Gracias por usar Calculadora PyGOLD!{Color.RESET}\n")
                break

def main():
    calc = CalculadoraTUI()
    calc.ejecutar()

if __name__ == '__main__':
    main()
