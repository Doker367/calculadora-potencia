#!/usr/bin/env python3
"""
Calculadora PyGOLD con Interfaz Gráfica Mejorada
Una interfaz visual moderna con gradientes y animaciones para PyGOLD
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, Canvas
import math
from datetime import datetime

# Agregar pygold al path
pygold_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9.1-sources')
sys.path.insert(0, pygold_path)

# Cambiar al directorio del demo donde están los archivos .cgt
demo_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9-demo', 'demo')
sys.path.insert(0, demo_path)

import pygold
from simplecalculator import *

class CalculadoraPyGOLD:
    # Paleta de colores moderna
    COLORES = {
        'fondo_principal': '#1a1a2e',
        'fondo_secundario': '#16213e',
        'fondo_display': '#0f3460',
        'acento_primary': '#e94560',
        'acento_secondary': '#533483',
        'texto_primary': '#eef1ff',
        'texto_secondary': '#b8c5d6',
        'success': '#06ffa5',
        'warning': '#f6b93b',
        'error': '#ee5a6f',
        'numero': '#4a90e2',
        'operador': '#9b59b6',
        'especial': '#e74c3c',
        'igual': '#27ae60',
    }
    
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 Calculadora PyGOLD - Parser Interactivo")
        self.root.geometry("900x700")
        self.root.configure(bg=self.COLORES['fondo_principal'])
        self.root.resizable(False, False)
        
        # Cambiar al directorio correcto
        os.chdir(demo_path)
        
        # Variables
        self.parser = None
        self.historial = []
        self.input_text = ''
        self.animacion_activa = False
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Crear interfaz
        self.crear_interfaz()
        
        # Inicializar parser
        self.inicializar_parser()
    
    def configurar_estilo(self):
        """Configura los estilos de ttk"""
        style = ttk.Style()
        style.theme_use('clam')
        
    def crear_interfaz(self):
        """Crea todos los elementos de la interfaz"""
        
        # ========== ENCABEZADO CON GRADIENTE ==========
        header_canvas = Canvas(
            self.root,
            height=100,
            bg=self.COLORES['fondo_principal'],
            highlightthickness=0
        )
        header_canvas.pack(fill=tk.X)
        
        # Crear gradiente
        for i in range(100):
            color = self.interpolar_color('#533483', '#e94560', i/100)
            header_canvas.create_line(0, i, 900, i, fill=color)
        
        # Título con efectos
        header_canvas.create_text(
            450, 35,
            text="🚀 CALCULADORA PYGOLD",
            font=('Arial', 28, 'bold'),
            fill=self.COLORES['texto_primary']
        )
        
        header_canvas.create_text(
            450, 65,
            text="Motor de Parsing LALR(1) • GOLD Parser Engine",
            font=('Arial', 11),
            fill=self.COLORES['texto_secondary']
        )
        
        # ========== ÁREA DE DISPLAY ==========
        display_frame = tk.Frame(self.root, bg=self.COLORES['fondo_principal'], pady=15)
        display_frame.pack(fill=tk.X, padx=20)
        
        # Label de expresión
        tk.Label(
            display_frame,
            text="📝 Expresión:",
            font=('Arial', 11, 'bold'),
            bg=self.COLORES['fondo_principal'],
            fg=self.COLORES['texto_secondary']
        ).pack(anchor='w', padx=5)
        
        # Entry de expresión con sombra
        entry_container = tk.Frame(display_frame, bg=self.COLORES['fondo_principal'])
        entry_container.pack(fill=tk.X, pady=(5, 15))
        
        # Sombra del entry
        shadow_frame = tk.Frame(
            entry_container,
            bg='#0a0a14',
            height=48
        )
        shadow_frame.pack(fill=tk.X, padx=2, pady=2)
        
        self.input_entry = tk.Entry(
            shadow_frame,
            font=('Consolas', 16, 'bold'),
            bg=self.COLORES['fondo_display'],
            fg=self.COLORES['success'],
            insertbackground=self.COLORES['success'],
            relief=tk.FLAT,
            bd=0,
            justify='left'
        )
        self.input_entry.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        self.input_entry.bind('<Return>', lambda e: self.evaluar())
        self.input_entry.bind('<KeyPress>', self.on_key_press)
        self.input_entry.focus()
        
        # Label de resultado
        tk.Label(
            display_frame,
            text="🎯 Resultado:",
            font=('Arial', 11, 'bold'),
            bg=self.COLORES['fondo_principal'],
            fg=self.COLORES['texto_secondary']
        ).pack(anchor='w', padx=5)
        
        # Display de resultado con efecto brillante
        resultado_container = tk.Frame(display_frame, bg=self.COLORES['fondo_principal'])
        resultado_container.pack(fill=tk.X, pady=5)
        
        resultado_shadow = tk.Frame(
            resultado_container,
            bg='#0a0a14',
            height=70
        )
        resultado_shadow.pack(fill=tk.X, padx=2, pady=2)
        
        self.resultado_label = tk.Label(
            resultado_shadow,
            text="0",
            font=('Consolas', 36, 'bold'),
            bg=self.COLORES['fondo_display'],
            fg=self.COLORES['success'],
            anchor='e',
            padx=20,
            pady=15
        )
        self.resultado_label.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        
        # ========== BOTONES DE ACCIÓN ==========
        actions_frame = tk.Frame(self.root, bg=self.COLORES['fondo_principal'])
        actions_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        # Botón Evaluar con gradiente
        self.btn_evaluar = tk.Button(
            actions_frame,
            text="⚡ EVALUAR",
            font=('Arial', 13, 'bold'),
            bg=self.COLORES['acento_primary'],
            fg='white',
            command=self.evaluar,
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor='hand2',
            activebackground=self.COLORES['error']
        )
        self.btn_evaluar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        self.btn_evaluar.bind('<Enter>', lambda e: self.btn_evaluar.configure(bg=self.COLORES['error']))
        self.btn_evaluar.bind('<Leave>', lambda e: self.btn_evaluar.configure(bg=self.COLORES['acento_primary']))
        
        # Botón Limpiar
        btn_limpiar = tk.Button(
            actions_frame,
            text="🗑️ LIMPIAR",
            font=('Arial', 13, 'bold'),
            bg=self.COLORES['especial'],
            fg='white',
            command=self.limpiar_todo,
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor='hand2',
            activebackground='#c0392b'
        )
        btn_limpiar.pack(side=tk.LEFT, padx=5)
        btn_limpiar.bind('<Enter>', lambda e: btn_limpiar.configure(bg='#c0392b'))
        btn_limpiar.bind('<Leave>', lambda e: btn_limpiar.configure(bg=self.COLORES['especial']))
        
        # Botón Historial
        btn_historial = tk.Button(
            actions_frame,
            text="📋 VER TODO",
            font=('Arial', 13, 'bold'),
            bg=self.COLORES['operador'],
            fg='white',
            command=self.mostrar_historial_completo,
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor='hand2',
            activebackground='#8e44ad'
        )
        btn_historial.pack(side=tk.LEFT, padx=(5, 0))
        btn_historial.bind('<Enter>', lambda e: btn_historial.configure(bg='#8e44ad'))
        btn_historial.bind('<Leave>', lambda e: btn_historial.configure(bg=self.COLORES['operador']))
        
        # ========== PANEL DE BOTONES ==========
        botones_container = tk.Frame(self.root, bg=self.COLORES['fondo_principal'])
        botones_container.pack(fill=tk.BOTH, padx=20, pady=10)
        
        # Definir botones con colores
        botones = [
            [('7', 'numero'), ('8', 'numero'), ('9', 'numero'), ('÷', 'operador'), ('⌫', 'borrar')],
            [('4', 'numero'), ('5', 'numero'), ('6', 'numero'), ('×', 'operador'), ('(', 'operador')],
            [('1', 'numero'), ('2', 'numero'), ('3', 'numero'), ('−', 'operador'), (')', 'operador')],
            [('0', 'numero'), ('.', 'numero'), ('^', 'operador'), ('+', 'operador'), ('=', 'igual')]
        ]
        
        colores_botones = {
            'numero': (self.COLORES['numero'], '#5fadf5'),
            'operador': (self.COLORES['operador'], '#b370ca'),
            'borrar': (self.COLORES['especial'], '#f56c75'),
            'igual': (self.COLORES['igual'], '#32c76f')
        }
        
        for i, fila in enumerate(botones):
            fila_frame = tk.Frame(botones_container, bg=self.COLORES['fondo_principal'])
            fila_frame.pack(fill=tk.BOTH, expand=True, pady=3)
            
            for j, (btn_text, tipo) in enumerate(fila):
                color_normal, color_hover = colores_botones[tipo]
                
                # Mapear símbolos especiales
                texto_real = btn_text
                if btn_text == '÷':
                    texto_real = '/'
                elif btn_text == '×':
                    texto_real = '*'
                elif btn_text == '−':
                    texto_real = '-'
                elif btn_text == '⌫':
                    texto_real = 'BACK'
                
                if btn_text == '=':
                    cmd = self.evaluar
                elif btn_text == '⌫':
                    cmd = self.borrar_ultimo
                else:
                    cmd = lambda t=texto_real: self.insertar_texto(t)
                
                btn = tk.Button(
                    fila_frame,
                    text=btn_text,
                    font=('Arial', 18, 'bold'),
                    bg=color_normal,
                    fg='white',
                    relief=tk.FLAT,
                    cursor='hand2',
                    command=cmd,
                    activebackground=color_hover
                )
                btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=3)
                
                # Efectos hover con animación
                btn.bind('<Enter>', lambda e, b=btn, c=color_hover: self.animar_boton_enter(b, c))
                btn.bind('<Leave>', lambda e, b=btn, c=color_normal: self.animar_boton_leave(b, c))
        
        # ========== HISTORIAL MEJORADO ==========
        historial_frame = tk.Frame(self.root, bg=self.COLORES['fondo_principal'])
        historial_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 5))
        
        # Encabezado del historial
        hist_header = tk.Frame(historial_frame, bg=self.COLORES['fondo_secundario'], height=35)
        hist_header.pack(fill=tk.X)
        
        tk.Label(
            hist_header,
            text="� Historial de Cálculos",
            font=('Arial', 12, 'bold'),
            bg=self.COLORES['fondo_secundario'],
            fg=self.COLORES['texto_primary']
        ).pack(side=tk.LEFT, padx=15, pady=8)
        
        # Texto del historial
        self.historial_text = scrolledtext.ScrolledText(
            historial_frame,
            font=('Consolas', 11),
            bg=self.COLORES['fondo_secundario'],
            fg=self.COLORES['success'],
            insertbackground=self.COLORES['success'],
            relief=tk.FLAT,
            height=6,
            state='disabled',
            wrap=tk.WORD
        )
        self.historial_text.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Tags para colores en historial
        self.historial_text.tag_config('expresion', foreground=self.COLORES['warning'])
        self.historial_text.tag_config('resultado', foreground=self.COLORES['success'], font=('Consolas', 11, 'bold'))
        self.historial_text.tag_config('error', foreground=self.COLORES['error'])
        
        # ========== BARRA DE ESTADO MEJORADA ==========
        status_container = tk.Frame(self.root, bg=self.COLORES['fondo_secundario'], height=40)
        status_container.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_bar = tk.Label(
            status_container,
            text="✓ Parser inicializado • Listo para evaluar expresiones",
            font=('Arial', 10),
            bg=self.COLORES['fondo_secundario'],
            fg=self.COLORES['success'],
            anchor='w',
            padx=15,
            pady=10
        )
        self.status_bar.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Reloj en tiempo real
        self.clock_label = tk.Label(
            status_container,
            text=datetime.now().strftime("%H:%M:%S"),
            font=('Arial', 10, 'bold'),
            bg=self.COLORES['fondo_secundario'],
            fg=self.COLORES['texto_secondary'],
            padx=15
        )
        self.clock_label.pack(side=tk.RIGHT)
        self.actualizar_reloj()
    
    def interpolar_color(self, color1, color2, t):
        """Interpola entre dos colores hexadecimales"""
        r1, g1, b1 = int(color1[1:3], 16), int(color1[3:5], 16), int(color1[5:7], 16)
        r2, g2, b2 = int(color2[1:3], 16), int(color2[3:5], 16), int(color2[5:7], 16)
        
        r = int(r1 + (r2 - r1) * t)
        g = int(g1 + (g2 - g1) * t)
        b = int(b1 + (b2 - b1) * t)
        
        return f'#{r:02x}{g:02x}{b:02x}'
    
    def animar_boton_enter(self, boton, color):
        """Animación al pasar el mouse sobre un botón"""
        boton.configure(bg=color)
    
    def animar_boton_leave(self, boton, color):
        """Animación al salir el mouse de un botón"""
        boton.configure(bg=color)
    
    def on_key_press(self, event):
        """Maneja las teclas presionadas"""
        # Agregar feedback visual al escribir
        self.input_entry.configure(bg=self.COLORES['fondo_display'])
    
    def borrar_ultimo(self):
        """Borra el último carácter"""
        contenido = self.input_entry.get()
        self.input_entry.delete(0, tk.END)
        self.input_entry.insert(0, contenido[:-1])
    
    def actualizar_reloj(self):
        """Actualiza el reloj en tiempo real"""
        ahora = datetime.now().strftime("%H:%M:%S")
        self.clock_label.config(text=ahora)
        self.root.after(1000, self.actualizar_reloj)
    
    def mostrar_historial_completo(self):
        """Muestra una ventana con el historial completo"""
        if not self.historial:
            messagebox.showinfo("Historial", "El historial está vacío")
            return
        
        # Ventana de historial
        hist_window = tk.Toplevel(self.root)
        hist_window.title("📊 Historial Completo")
        hist_window.geometry("600x400")
        hist_window.configure(bg=self.COLORES['fondo_principal'])
        
        # Título
        tk.Label(
            hist_window,
            text="📊 Historial de Cálculos",
            font=('Arial', 16, 'bold'),
            bg=self.COLORES['fondo_principal'],
            fg=self.COLORES['texto_primary']
        ).pack(pady=15)
        
        # Lista de historial
        hist_text = scrolledtext.ScrolledText(
            hist_window,
            font=('Consolas', 11),
            bg=self.COLORES['fondo_secundario'],
            fg=self.COLORES['success'],
            relief=tk.FLAT
        )
        hist_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        for i, (expr, result) in enumerate(reversed(self.historial), 1):
            hist_text.insert(tk.END, f"{i:3}. {expr} = {result}\n")
        
        hist_text.config(state='disabled')
        
    def inicializar_parser(self):
        """Inicializa el parser de PyGOLD"""
        try:
            self.parser = pygold.Parser('simplecalculator.cgt', 'utf-8')
            self.parser.onToken = self.on_token
            self.parser.onReduction = self.on_reduction
            self.actualizar_status("✓ Parser PyGOLD listo", "#00ff00")
        except Exception as e:
            self.actualizar_status(f"✗ Error al inicializar parser: {e}", "#ff0000")
            messagebox.showerror("Error", f"No se pudo inicializar el parser:\n{e}")
    
    def on_token(self, parser, token):
        """Callback para procesar tokens"""
        self.input_text += token.data
        
        if token.index == SYMBOL_NUMBER:
            token.data = float(token.data)
    
    def on_reduction(self, parser, reduction, tokens):
        """Callback para procesar reducciones (aplicación de reglas)"""
        rule = reduction.data.rule.index
        
        try:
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
                if tokens[2].data == 0:
                    raise ValueError("División por cero")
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
        except Exception as e:
            raise ValueError(f"Error en evaluación: {e}")
    
    def insertar_texto(self, texto):
        """Inserta texto en el input"""
        self.input_entry.insert(tk.END, texto)
        self.input_entry.focus()
    
    def evaluar(self):
        """Evalúa la expresión ingresada"""
        expresion = self.input_entry.get().strip()
        
        if not expresion:
            self.actualizar_status("⚠ Ingresa una expresión", "#ffaa00")
            return
        
        try:
            self.actualizar_status("⚙️ Parseando...", "#00aaff")
            self.root.update()
            
            self.input_text = ''
            self.parser.openText(expresion)
            resultado = self.parser.parse()
            self.parser.close()
            
            # Mostrar resultado
            self.resultado_label.config(text=str(resultado))
            
            # Agregar al historial
            self.agregar_historial(expresion, resultado)
            
            # Limpiar input
            self.input_entry.delete(0, tk.END)
            
            self.actualizar_status(f"✓ Evaluado correctamente", "#00ff00")
            
        except Exception as e:
            self.resultado_label.config(text="ERROR")
            self.actualizar_status(f"✗ Error: {str(e)}", "#ff0000")
            messagebox.showerror("Error de Parsing", str(e))
    
    def agregar_historial(self, expresion, resultado):
        """Agrega una entrada al historial con colores"""
        self.historial.append((expresion, resultado))
        
        self.historial_text.config(state='normal')
        
        # Agregar con colores
        hora = datetime.now().strftime("%H:%M:%S")
        self.historial_text.insert('1.0', f"[{hora}] ", 'hora')
        self.historial_text.insert('1.1', f"{expresion}", 'expresion')
        self.historial_text.insert('end-1c', f" = ", 'igual')
        self.historial_text.insert('end-1c', f"{resultado}\n", 'resultado')
        
        self.historial_text.config(state='disabled')
        
        # Animar el resultado
        self.animar_resultado()
    
    def animar_resultado(self):
        """Anima el cambio de resultado"""
        colores = [self.COLORES['success'], self.COLORES['warning'], self.COLORES['success']]
        self.animar_color_resultado(colores, 0)
    
    def animar_color_resultado(self, colores, index):
        """Anima el color del resultado"""
        if index < len(colores):
            self.resultado_label.config(fg=colores[index])
            self.root.after(100, lambda: self.animar_color_resultado(colores, index + 1))
    
    def limpiar_todo(self):
        """Limpia todo"""
        self.input_entry.delete(0, tk.END)
        self.resultado_label.config(text="0")
        self.historial_text.config(state='normal')
        self.historial_text.delete('1.0', tk.END)
        self.historial_text.config(state='disabled')
        self.historial.clear()
        self.actualizar_status("✓ Todo limpio", "#00ff00")
    
    def actualizar_status(self, mensaje, color):
        """Actualiza la barra de estado"""
        self.status_bar.config(text=mensaje, fg=color)

def main():
    root = tk.Tk()
    app = CalculadoraPyGOLD(root)
    root.mainloop()

if __name__ == '__main__':
    main()
