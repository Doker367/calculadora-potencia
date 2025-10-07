# 🚀 Calculadora PyGOLD

Una calculadora avanzada con motor de parsing LALR(1) usando GOLD Parser Engine. Incluye múltiples interfaces: terminal interactiva, interfaz gráfica (Tkinter), interfaz TUI con diseño ASCII, y servidor web.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## ✨ Características

- 🎯 **Motor de Parsing LALR(1)** - Basado en GOLD Parser Engine
- 🎨 **4 Interfaces Diferentes** - Terminal, GUI, TUI y Web
- 🌈 **Diseño Moderno** - Colores vibrantes y animaciones
- 📊 **Historial de Cálculos** - Guarda todas tus operaciones
- ⚡ **Tiempo Real** - Respuesta instantánea
- 🔧 **Operadores Completos** - +, -, *, /, ^, paréntesis

## 📸 Screenshots

### Interfaz Gráfica (Tkinter)
```
🚀 CALCULADORA PYGOLD - Parser Interactivo
╔══════════════════════════════════════╗
║  Expresión: 2 + 3 * 4                ║
║  Resultado: 14.0                     ║
╠══════════════════════════════════════╣
║  [7] [8] [9] [÷] [⌫]                ║
║  [4] [5] [6] [×] [(]                ║
║  [1] [2] [3] [−] [)]                ║
║  [0] [.] [^] [+] [=]                ║
╚══════════════════════════════════════╝
```

### Terminal Interactiva
```
➜ 2 + 3 * 4
  ✓ 14.0

➜ (10 + 5) / 3
  ✓ 5.0
```

## 🚀 Instalación

```bash
# Clonar el repositorio
git clone https://github.com/Doker367/calculadora-potencia.git
cd calculadora-potencia

# No requiere instalaciones adicionales (usa Python estándar)
# Para la interfaz web (opcional):
pip3 install flask
```

## 💻 Uso Rápido

### Opción 1: Launcher (Menú Interactivo)
```bash
python3 launcher.py
```

### Opción 2: Interfaz Gráfica (GUI)
```bash
python3 calculadora_gui.py
```

### Opción 3: Terminal Interactiva
```bash
python3 calculadora_interactiva.py
```

### Opción 4: Interfaz TUI (Gráfica en Terminal)
```bash
python3 calculadora_grafica_tui.py
```

### Opción 5: Servidor Web
```bash
python3 calculadora_web.py
# Abre http://localhost:5000 en tu navegador
```

## 📚 Interfaces Disponibles

| Interfaz | Descripción | Comando | Requiere |
|----------|-------------|---------|----------|
| **GUI (Tkinter)** | Ventana gráfica moderna | `python3 calculadora_gui.py` | Tkinter (incluido) |
| **Terminal** | Terminal con colores | `python3 calculadora_interactiva.py` | Nada |
| **TUI** | Gráfica en terminal | `python3 calculadora_grafica_tui.py` | Nada |
| **Web** | Navegador | `python3 calculadora_web.py` | Flask |
| **Demo** | Ejemplos básicos | `python3 demo_simple.py` | Nada |

## 🎯 Operadores Soportados

| Operador | Descripción | Ejemplo | Resultado |
|----------|-------------|---------|-----------|
| `+` | Suma | `2 + 3` | `5.0` |
| `-` | Resta | `10 - 4` | `6.0` |
| `*` | Multiplicación | `5 * 6` | `30.0` |
| `/` | División | `20 / 4` | `5.0` |
| `^` | Potencia | `2 ^ 3` | `8.0` |
| `( )` | Paréntesis | `(2+3)*4` | `20.0` |
| `-` | Negación | `-5+3` | `-2.0` |

## 💡 Ejemplos

```python
# Expresiones simples
2 + 3              # 5.0
10 - 4             # 6.0
5 * 6              # 30.0

# Con paréntesis
(2 + 3) * 4        # 20.0
(10 + 5) / 3       # 5.0

# Potencias
2 ^ 3              # 8.0
10 ^ 2             # 100.0

# Expresiones complejas
(2 + 3) * 4 - 10 / 2    # 15.0
2 ^ 3 + 4 * 5           # 28.0
```

## 🔧 Comandos (Terminal Interactiva)

- `ayuda` - Muestra todos los operadores
- `ejemplos` - Muestra ejemplos de uso
- `historial` - Ver historial completo
- `limpiar` - Limpiar historial
- `salir` - Salir del programa

## 🏗️ Arquitectura

Este proyecto utiliza **PyGOLD**, un motor de parsing LALR(1) para Python:

```
┌─────────────────────────────────────┐
│   Tu Expresión: "2 + 3 * 4"        │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   Tokenizer (DFA)                   │
│   Convierte texto en tokens         │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   Parser LALR(1)                    │
│   Aplica reglas gramaticales        │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   onReduction Callback              │
│   Evalúa cada operación             │
└──────────────┬──────────────────────┘
               │
               ▼
        Resultado: 14.0
```

## 📁 Estructura del Proyecto

```
calculadora-potencia/
├── calculadora_gui.py           # Interfaz gráfica (Tkinter)
├── calculadora_interactiva.py   # Terminal con colores
├── calculadora_grafica_tui.py   # Gráfica en terminal
├── calculadora_web.py           # Servidor web Flask
├── demo_simple.py               # Demo básico
├── launcher.py                  # Menú de selección
├── pygold-0.9.1-sources/        # Motor PyGOLD
│   └── pygold/                  # Paquete del parser
├── pygold-0.9-demo/             # Archivos de gramática
│   └── demo/
│       ├── simplecalculator.cgt # Tabla compilada
│       ├── simplecalculator.py  # Constantes
│       └── simplecalculator.grm # Gramática
├── templates/                   # Templates web
│   └── calculadora.html
├── GUIA_USO_PYGOLD.md          # Guía completa
├── README_INTERFACES.md         # Guía de interfaces
└── README.md                    # Este archivo
```

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Ideas para mejoras:

- [ ] Agregar funciones matemáticas (sin, cos, log, sqrt)
- [ ] Soporte para variables
- [ ] Graficador de funciones
- [ ] Modo científico
- [ ] API REST
- [ ] Tests unitarios

## 📝 To-Do

- [x] Interfaz gráfica Tkinter
- [x] Terminal interactiva con colores
- [x] Interfaz TUI
- [x] Servidor web
- [x] Historial de cálculos
- [ ] Funciones matemáticas
- [ ] Variables
- [ ] Graficador

## 🐛 Problemas Conocidos

- La interfaz web requiere Flask instalado
- La GUI requiere entorno gráfico (X11/Wayland)
- Si no tienes display, usa la versión TUI o Terminal

## 📖 Documentación

- [Guía de Uso de PyGOLD](GUIA_USO_PYGOLD.md)
- [Guía de Interfaces](README_INTERFACES.md)
- [Resumen Completo](RESUMEN_COMPLETO.md)

## 🙏 Créditos

- **PyGOLD** - Motor de parsing por Milosz A. Krajewski
- **GOLD Parser** - Devin Cook
- Conversión a Python 3 y interfaces por Doker367

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver archivo `LICENSE` para más detalles.

## 🌟 Agradecimientos

Gracias a la comunidad de GOLD Parser y a todos los que contribuyen al proyecto PyGOLD.

---

**⭐ Si te gusta este proyecto, dale una estrella en GitHub!**

Hecho con ❤️ usando PyGOLD
