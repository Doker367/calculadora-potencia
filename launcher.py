#!/usr/bin/env python3
"""
Launcher para Calculadora PyGOLD
Permite elegir entre diferentes interfaces
"""

import sys
import os

# Colores para terminal
class Color:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    END = '\033[0m'

def limpiar_pantalla():
    os.system('clear' if os.name != 'nt' else 'cls')

def mostrar_menu():
    limpiar_pantalla()
    print(f"\n{Color.CYAN}{Color.BOLD}{'='*70}{Color.END}")
    print(f"{Color.GREEN}{Color.BOLD}{'  🚀 CALCULADORA PYGOLD - Selector de Interfaz  ':^70}{Color.END}")
    print(f"{Color.CYAN}{Color.BOLD}{'='*70}{Color.END}\n")
    
    print(f"{Color.YELLOW}Selecciona la interfaz que deseas usar:{Color.END}\n")
    
    print(f"{Color.GREEN}{Color.BOLD}1.{Color.END} {Color.CYAN}Terminal Interactiva{Color.END}")
    print(f"   Interfaz mejorada en terminal con colores y historial")
    print(f"   {Color.YELLOW}✓ Rápida y ligera{Color.END}")
    print()
    
    print(f"{Color.GREEN}{Color.BOLD}2.{Color.END} {Color.CYAN}Interfaz Gráfica (Tkinter){Color.END}")
    print(f"   Ventana con botones y diseño visual")
    print(f"   {Color.YELLOW}✓ Más intuitiva{Color.END}")
    print()
    
    print(f"{Color.GREEN}{Color.BOLD}3.{Color.END} {Color.CYAN}Demo Simple{Color.END}")
    print(f"   Demo original con ejemplos básicos")
    print(f"   {Color.YELLOW}✓ Simple y directa{Color.END}")
    print()
    
    print(f"{Color.GREEN}{Color.BOLD}4.{Color.END} {Color.CYAN}Servidor Web (Flask){Color.END}")
    print(f"   Interfaz web accesible desde el navegador")
    print(f"   {Color.YELLOW}✓ Moderna y elegante{Color.END}")
    print()
    
    print(f"{Color.RED}{Color.BOLD}0.{Color.END} Salir")
    print()

def ejecutar_opcion(opcion):
    if opcion == '1':
        print(f"\n{Color.GREEN}Iniciando Terminal Interactiva...{Color.END}\n")
        os.system('python3 calculadora_interactiva.py')
    
    elif opcion == '2':
        print(f"\n{Color.GREEN}Iniciando Interfaz Gráfica...{Color.END}")
        print(f"{Color.YELLOW}Nota: Requiere entorno gráfico (X11/Wayland){Color.END}\n")
        try:
            os.system('python3 calculadora_gui.py')
        except Exception as e:
            print(f"{Color.RED}Error: {e}{Color.END}")
            print(f"{Color.YELLOW}Es posible que no tengas entorno gráfico disponible{Color.END}")
            input("\nPresiona Enter para continuar...")
    
    elif opcion == '3':
        print(f"\n{Color.GREEN}Iniciando Demo Simple...{Color.END}\n")
        os.system('python3 demo_simple.py')
    
    elif opcion == '4':
        print(f"\n{Color.GREEN}Iniciando Servidor Web...{Color.END}")
        print(f"{Color.YELLOW}Nota: Requiere Flask instalado{Color.END}\n")
        try:
            os.system('python3 calculadora_web.py')
        except Exception as e:
            print(f"{Color.RED}Error: {e}{Color.END}")
            print(f"{Color.YELLOW}Instala Flask con: pip3 install flask{Color.END}")
            input("\nPresiona Enter para continuar...")
    
    elif opcion == '0':
        print(f"\n{Color.CYAN}👋 ¡Hasta luego!{Color.END}\n")
        sys.exit(0)
    
    else:
        print(f"\n{Color.RED}Opción inválida. Intenta de nuevo.{Color.END}")
        input("\nPresiona Enter para continuar...")

def main():
    # Cambiar al directorio correcto
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    while True:
        mostrar_menu()
        try:
            opcion = input(f"{Color.BOLD}Selecciona una opción [0-4]: {Color.END}").strip()
            ejecutar_opcion(opcion)
        except KeyboardInterrupt:
            print(f"\n\n{Color.CYAN}👋 ¡Hasta luego!{Color.END}\n")
            break
        except Exception as e:
            print(f"\n{Color.RED}Error: {e}{Color.END}")
            input("\nPresiona Enter para continuar...")

if __name__ == '__main__':
    main()
