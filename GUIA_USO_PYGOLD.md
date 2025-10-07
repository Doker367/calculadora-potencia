# 🚀 Guía de Uso de PyGOLD

## ¿Qué es PyGOLD?

PyGOLD es un **motor de análisis sintáctico (parser)** para Python que utiliza tablas de parsing generadas por **GOLD Parser Builder**. Es ideal para crear intérpretes, compiladores y procesadores de lenguajes personalizados.

---

## 📦 Estructura del Proyecto

```
tu-proyecto/
├── pygold-0.9.1-sources/   # Módulo PyGOLD
│   └── pygold/
│       ├── Parser.py
│       ├── Symbol.py
│       └── ...
├── tu_gramatica.cgt         # Tabla compilada por GOLD Parser Builder
├── tu_gramatica_constantes.py  # Constantes generadas automáticamente
└── tu_parser.py             # Tu implementación del parser
```

---

## 🎯 Cómo usar PyGOLD - Paso a Paso

### 1. **Importar el módulo**

```python
import sys
sys.path.insert(0, 'ruta/a/pygold-0.9.1-sources')

import pygold
from tu_archivo_constantes import *  # SYMBOL_*, RULE_*
```

### 2. **Crear el Parser**

```python
# Crear instancia del parser con tu archivo .cgt
parser = pygold.Parser('tu_gramatica.cgt', 'utf-8')
```

### 3. **Definir callbacks**

#### **onToken** - Procesar cada token leído

```python
def onToken(parser, token):
    """
    Se llama cuando se lee un token del input
    
    Args:
        parser: El objeto Parser
        token: Objeto Token con:
            - token.data: El texto del token
            - token.index: El tipo de token (SYMBOL_*)
    """
    # Ejemplo: convertir números
    if token.index == SYMBOL_NUMBER:
        token.data = float(token.data)
    
    # Ejemplo: guardar variables
    if token.index == SYMBOL_IDENTIFIER:
        token.data = mi_tabla_simbolos.get(token.data, token.data)

# Asignar el callback
parser.onToken = onToken
```

#### **onReduction** - Aplicar reglas gramaticales

```python
def onReduction(parser, reduction, tokens):
    """
    Se llama cuando se aplica una regla gramatical
    
    Args:
        parser: El objeto Parser
        reduction: Objeto Reduction con:
            - reduction.data: Donde guardar el resultado
            - reduction.data.rule.index: ID de la regla (RULE_*)
        tokens: Lista de tokens/reducciones hijas
            - tokens[i].data: Datos procesados del elemento i
    """
    rule = reduction.data.rule.index
    
    # Ejemplo: <Expression> ::= <Expression> '+' <Mult Exp>
    if rule == RULE_EXPRESSION_ADD_PLUS:
        # tokens[0] = primer <Expression>
        # tokens[1] = el símbolo '+'
        # tokens[2] = <Mult Exp>
        reduction.data = tokens[0].data + tokens[2].data
    
    # Ejemplo: <Expression> ::= <Expression> '-' <Mult Exp>
    elif rule == RULE_EXPRESSION_ADD_MINUS:
        reduction.data = tokens[0].data - tokens[2].data
    
    # Ejemplo: <Expression> ::= <Mult Exp> (regla transparente)
    elif rule == RULE_EXPRESSION:
        reduction.data = tokens[0].data
    
    # ... más reglas ...

# Asignar el callback
parser.onReduction = onReduction
```

### 4. **Parsear input**

```python
# Desde string
parser.openText('2 + 3 * 4')

# O desde archivo
# parser.openFile('entrada.txt')

# Ejecutar el parsing
resultado = parser.parse()

# Cerrar el parser
parser.close()

print(f"Resultado: {resultado}")
```

---

## 📚 Ejemplo Completo: Calculadora

```python
#!/usr/bin/env python3
import sys
sys.path.insert(0, 'pygold-0.9.1-sources')

import pygold
from simplecalculator import *

def onToken(parser, token):
    if token.index == SYMBOL_NUMBER:
        token.data = float(token.data)

def onReduction(parser, reduction, tokens):
    rule = reduction.data.rule.index
    
    # Operaciones aritméticas
    if rule == RULE_EXPRESSION_ADD_PLUS:
        reduction.data = tokens[0].data + tokens[2].data
    elif rule == RULE_EXPRESSION_ADD_MINUS:
        reduction.data = tokens[0].data - tokens[2].data
    elif rule == RULE_EXPRESSION_MUL_TIMES:
        reduction.data = tokens[0].data * tokens[2].data
    elif rule == RULE_EXPRESSION_MUL_DIV:
        reduction.data = tokens[0].data / tokens[2].data
    elif rule == RULE_EXPRESSION_POW_CARET:
        reduction.data = tokens[0].data ** tokens[2].data
    elif rule == RULE_EXPRESSION_NEG_MINUS:
        reduction.data = -tokens[1].data
    elif rule == RULE_R_VALUE_LPARAN_RPARAN:
        reduction.data = tokens[1].data  # Paréntesis
    else:
        # Regla transparente - pasar el valor
        if len(tokens) > 0:
            reduction.data = tokens[0].data

# Crear parser
p = pygold.Parser('simplecalculator.cgt', 'utf-8')
p.onToken = onToken
p.onReduction = onReduction

# Evaluar expresiones
expresiones = ['2+3', '10-4', '5*6', '2^3', '(2+3)*4']

for expr in expresiones:
    p.openText(expr)
    resultado = p.parse()
    p.close()
    print(f"{expr} = {resultado}")
```

---

## 🔑 Conceptos Clave

### **Símbolos (SYMBOL_*)**
- Representan los **tokens** (terminales) de tu gramática
- Ejemplos: `SYMBOL_NUMBER`, `SYMBOL_PLUS`, `SYMBOL_IDENTIFIER`

### **Reglas (RULE_*)**
- Representan las **producciones** (no-terminales) de tu gramática
- Ejemplo: `RULE_EXPRESSION_ADD_PLUS` para `<Expression> ::= <Expression> '+' <Mult Exp>`

### **Token**
- Un elemento léxico leído del input
- Tiene `.data` (contenido) y `.index` (tipo)

### **Reduction**
- Una aplicación de una regla gramatical
- En `.data` guardas el resultado procesado
- En `.data.rule.index` está el ID de la regla aplicada

---

## 🎨 Casos de Uso

### **1. Calculadora**
- Evaluar expresiones matemáticas
- Soportar operadores, paréntesis, funciones

### **2. Lenguaje de Scripting**
- Variables, asignaciones
- Estructuras de control (if, while, for)
- Funciones personalizadas

### **3. Procesador de Configuración**
- Archivos INI avanzados
- Formatos de datos personalizados

### **4. Compilador/Intérprete**
- Mini-lenguaje personalizado
- DSL (Domain Specific Language)

---

## 📝 Archivo de Constantes

GOLD Parser Builder puede generar automáticamente el archivo de constantes Python con todos los `SYMBOL_*` y `RULE_*`. 

Si no lo tienes, puedes:
1. Abrirlo en GOLD Parser Builder
2. Tools → Generate → Python Constants
3. O crearlo manualmente basándote en tu gramática

---

## ⚡ Tips y Mejores Prácticas

1. **Siempre procesa números en `onToken`**
   ```python
   if token.index == SYMBOL_NUMBER:
       token.data = float(token.data)
   ```

2. **Usa reglas transparentes para simplificar**
   ```python
   # Para reglas como <A> ::= <B>, simplemente pasa el valor
   reduction.data = tokens[0].data
   ```

3. **Maneja errores gracefully**
   ```python
   try:
       resultado = parser.parse()
   except Exception as e:
       print(f"Error de parsing: {e}")
   ```

4. **Reutiliza el parser**
   ```python
   # No necesitas crear nuevo parser cada vez
   parser.close()
   parser.openText(nueva_expresion)
   resultado = parser.parse()
   ```

---

## 🛠️ Troubleshooting

### Error: "No module named 'pygold'"
```python
# Asegúrate de agregar la ruta correcta
sys.path.insert(0, '/ruta/completa/a/pygold-0.9.1-sources')
```

### Error: "File has no valid CGT header"
- Tu archivo .cgt está corrupto o no es válido
- Regenera con GOLD Parser Builder

### Resultados incorrectos
- Verifica tus callbacks `onReduction`
- Imprime `tokens[i].data` para debug
- Asegúrate de procesar todas las reglas necesarias

---

## 🎓 Ejecutar el Demo

```bash
cd /home/doker/.local/share/Trash/files/krajewski-python-source-v0.9.1
python3 demo_simple.py
```

---

## 📚 Recursos Adicionales

- **GOLD Parser Builder**: http://www.devincook.com/goldparser
- **Documentación CGT**: http://goldparser.org/doc/
- **Ejemplos**: Revisa `pygold-0.9-demo/demo/Main.py`

---

¡Feliz Parsing! 🎉
