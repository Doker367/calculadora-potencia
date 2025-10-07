#!/usr/bin/env python3
"""
Calculadora PyGOLD con Interfaz Web
Servidor Flask para interactuar con PyGOLD desde el navegador
"""

import sys
import os
from flask import Flask, render_template, request, jsonify

# Agregar pygold al path
pygold_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9.1-sources')
sys.path.insert(0, pygold_path)

# Cambiar al directorio del demo donde están los archivos .cgt
demo_path = os.path.join(os.path.dirname(__file__), 'pygold-0.9-demo', 'demo')
sys.path.insert(0, demo_path)
os.chdir(demo_path)

import pygold
from simplecalculator import *

app = Flask(__name__)

class CalculadoraParser:
    def __init__(self):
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
    
    def evaluar(self, expresion):
        try:
            self.input_text = ''
            self.parser.openText(expresion)
            resultado = self.parser.parse()
            self.parser.close()
            return {'exito': True, 'resultado': resultado, 'expresion': expresion}
        except Exception as e:
            return {'exito': False, 'error': str(e), 'expresion': expresion}

calculadora = CalculadoraParser()

@app.route('/')
def index():
    return render_template('calculadora.html')

@app.route('/evaluar', methods=['POST'])
def evaluar():
    data = request.json
    expresion = data.get('expresion', '')
    return jsonify(calculadora.evaluar(expresion))

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Calculadora PyGOLD - Interfaz Web")
    print("="*60)
    print("\n📱 Abre tu navegador en: http://localhost:5000")
    print("\n⚠️  Presiona Ctrl+C para detener el servidor\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
