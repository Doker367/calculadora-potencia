# 🎨 Calculadora PyGOLD - Interfaces Gráficas

¡Ahora PyGOLD tiene **4 interfaces diferentes** para que elijas la que más te guste!

---

## 🚀 Inicio Rápido

### Opción 1: Usar el Launcher (Recomendado)

```bash
python3 launcher.py
```

El launcher te mostrará un menú para elegir entre todas las interfaces disponibles.

---

## 📱 Interfaces Disponibles

### 1. 💻 **Terminal Interactiva** (Recomendada)

La más rápida y funcional. Con colores, historial y comandos útiles.

```bash
python3 calculadora_interactiva.py
```

**Características:**
- ✅ Colores y formato bonito
- ✅ Historial de cálculos
- ✅ Comandos: ayuda, ejemplos, historial, limpiar
- ✅ Funciona en cualquier terminal
- ✅ No requiere instalaciones adicionales

**Comandos disponibles:**
- `ayuda` - Muestra ayuda
- `ejemplos` - Muestra ejemplos
- `historial` - Ver historial
- `limpiar` - Limpiar historial
- `salir` - Salir

**Ejemplo:**
```
➜ 2 + 3 * 4
  ✓ 14.0

➜ (10 + 5) / 3
  ✓ 5.0

➜ 2 ^ 8
  ✓ 256.0
```

---

### 2. 🖼️ **Interfaz Gráfica (Tkinter)**

Ventana visual con botones, al estilo calculadora tradicional.

```bash
python3 calculadora_gui.py
```

**Características:**
- ✅ Botones numéricos y operadores
- ✅ Display grande para el resultado
- ✅ Historial visual
- ✅ Diseño moderno oscuro
- ✅ Sin instalaciones (Tkinter viene con Python)

**Requisitos:**
- Entorno gráfico (X11/Wayland)
- Tkinter (generalmente ya incluido)

**Nota:** Si no tienes entorno gráfico disponible, usa la Terminal Interactiva.

---

### 3. 🌐 **Interfaz Web (Flask)**

Página web hermosa accesible desde tu navegador.

```bash
# Primero instalar Flask
pip3 install flask --break-system-packages

# Luego ejecutar
python3 calculadora_web.py
```

Luego abre tu navegador en: **http://localhost:5000**

**Características:**
- ✅ Diseño moderno y elegante
- ✅ Gradiente de fondo
- ✅ Botones animados
- ✅ Historial en tiempo real
- ✅ Accesible desde cualquier navegador

**Requisitos:**
- Flask instalado
- Puerto 5000 disponible

---

### 4. 📝 **Demo Simple**

La versión original, sin colores ni extras. Perfecta para ver ejemplos rápidos.

```bash
python3 demo_simple.py
```

**Características:**
- ✅ Ejemplos predefinidos
- ✅ Modo interactivo básico
- ✅ Sin dependencias

---

## 🎯 ¿Cuál Elegir?

| Interfaz | Recomendada para | Requiere |
|----------|-----------------|----------|
| **Terminal Interactiva** | Uso diario, más completa | Nada |
| **GUI (Tkinter)** | Usuarios que prefieren GUI | Entorno gráfico |
| **Web (Flask)** | Acceso desde navegador, demos | Flask instalado |
| **Demo Simple** | Pruebas rápidas | Nada |

---

## 🔧 Operadores Soportados

Todas las interfaces soportan:

| Operador | Descripción | Ejemplo | Resultado |
|----------|-------------|---------|-----------|
| `+` | Suma | `2 + 3` | `5.0` |
| `-` | Resta | `10 - 4` | `6.0` |
| `*` | Multiplicación | `5 * 6` | `30.0` |
| `/` | División | `20 / 4` | `5.0` |
| `^` | Potencia | `2 ^ 3` | `8.0` |
| `( )` | Paréntesis | `(2 + 3) * 4` | `20.0` |
| `-` (unario) | Negación | `-5 + 3` | `-2.0` |

---

## 💡 Ejemplos de Uso

### Expresiones Simples
```
2 + 3              = 5.0
10 - 4             = 6.0
5 * 6              = 30.0
20 / 4             = 5.0
```

### Con Paréntesis
```
(2 + 3) * 4        = 20.0
(10 + 5) / 3       = 5.0
```

### Con Potencias
```
2 ^ 3              = 8.0
10 ^ 2             = 100.0
2 ^ 8              = 256.0
```

### Expresiones Complejas
```
(2 + 3) * 4 - 10 / 2    = 15.0
2 ^ 3 + 4 * 5           = 28.0
((10 + 5) / 3) ^ 2      = 25.0
```

---

## 🐛 Troubleshooting

### Error: "No module named 'pygold'"
Ya está solucionado. Los scripts agregan automáticamente el path.

### Error: "No module named 'flask'"
Para la interfaz web, instala Flask:
```bash
pip3 install flask --break-system-packages
```

### La GUI no abre
Si estás en un servidor sin entorno gráfico, usa la Terminal Interactiva en su lugar.

### "Cannot connect to X server"
Tu sistema no tiene display gráfico. Usa Terminal Interactiva o Web.

---

## 📸 Screenshots

### Terminal Interactiva
```
==================================================================
  🚀 CALCULADORA PYGOLD - Motor de Parsing LALR(1)  
==================================================================

✓ Parser inicializado correctamente
💡 Escribe 'ayuda' para ver los comandos disponibles

➜ 2 + 3 * 4
  ✓ 14.0

➜ (10 + 5) / 3
  ✓ 5.0
```

---

## 🎓 Sobre PyGOLD

PyGOLD es un motor de parsing LALR(1) que usa tablas generadas por GOLD Parser Builder. Estas interfaces son ejemplos de cómo crear aplicaciones interactivas con parsers personalizados.

---

## 📚 Más Información

- **Guía de Uso**: Ver `GUIA_USO_PYGOLD.md`
- **Código Fuente**: Todos los archivos están comentados
- **GOLD Parser**: http://www.devincook.com/goldparser

---

## 🎉 ¡Disfruta!

¿Tienes ideas para más interfaces? ¡El código es fácil de extender!

Posibles mejoras futuras:
- 🔮 Soporte para funciones (sin, cos, log)
- 📊 Graficador de funciones
- 🔢 Variables y memoria
- 🌍 API REST
- 📱 App móvil con Kivy

---

**Creado con ❤️ usando PyGOLD**
