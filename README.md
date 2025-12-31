# Cursor Project

Proyecto de Python con utilidades básicas: contador de palabras y calculadora simple.

## 📋 Descripción

Este proyecto contiene dos herramientas útiles desarrolladas en Python:

- **Contador de Palabras**: Analiza archivos de texto para contar el total de palabras y generar un diccionario de frecuencias.
- **Calculadora Simple**: Realiza operaciones matemáticas básicas (suma, resta, multiplicación y división).

## ✨ Características

### Contador de Palabras (`contador.py`)

- Cuenta el total de palabras en un archivo de texto
- Genera un diccionario con la frecuencia de cada palabra
- Maneja errores de archivo no encontrado
- Soporta codificación UTF-8

### Calculadora Simple (`calculadora_simple.py`)

- Operaciones básicas: suma, resta, multiplicación y división
- Interfaz de línea de comandos interactiva
- Permite realizar múltiples operaciones en una sesión
- Comando "salir" para finalizar el programa

## 🚀 Instalación

### Requisitos

- Python 3.7 o superior

### Pasos de instalación

1. **Clonar o descargar el proyecto**

2. **Crear un entorno virtual (recomendado)**:

   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual**:
   - En Windows (PowerShell):

     ```
     bash
     venv\Scripts\Activate.ps1
     ```

   - En Windows (CMD):

     ```bash
     venv\Scripts\activate.bat
     ```

   - En Linux/Mac:

     ```bash
     source venv/bin/activate
     ```

4. **Instalar dependencias** (si es necesario):

   ```bash
   pip install -r requirements.txt
   ```

   **Nota**: Este proyecto utiliza solo la biblioteca estándar de Python (`re`), por lo que no requiere dependencias adicionales para funcionar. Si deseas formatear el código, puedes instalar Black:

   ```bash
   pip install black
   ```

## 📖 Uso

### Contador de Palabras

Ejecuta el script desde la línea de comandos:

```bash
python contador.py
```

El programa te pedirá la ruta del archivo de texto. Ejemplo:

```
Ingrese la ruta del archivo de texto: ejemplo.txt
El archivo de texto tiene 150 palabras.
{'hola': 5, 'mundo': 3, 'python': 2, ...}
```

**Uso como módulo**:

```python
from contador import ContadorDePalabras

contador = ContadorDePalabras()
contador.leer_archivo("mi_archivo.txt")
total, frecuencia = contador.contar_palabras()
print(f"Total de palabras: {total}")
print(f"Frecuencia: {frecuencia}")
```

### Calculadora Simple

Ejecuta el script desde la línea de comandos:

```bash
python calculadora_simple.py
```

Sigue las instrucciones en pantalla:

1. Ingresa la operación deseada: `suma`, `resta`, `multiplicacion`, o `division`
2. Ingresa el primer número
3. Ingresa el segundo número
4. El resultado se mostrará en pantalla
5. Puedes continuar con más operaciones o escribir `salir` para finalizar

**Ejemplo de uso**:

```text
Ingrese la operación: suma
Ingrese el primer número: 10
Ingrese el segundo número: 5
El resultado de la operación es: 15.0
Ingrese la operación: multiplicacion
Ingrese el primer número: 7
Ingrese el segundo número: 3
El resultado de la operación es: 21.0
Ingrese la operación: salir
```

**Uso como módulo**:

```python
from calculadora_simple import CalculadoraSimple

calc = CalculadoraSimple()
calc.operacion = "suma"
calc.numero1 = 10
calc.numero2 = 5
resultado = calc.realizar_operacion()
print(resultado)  # 15.0
```

## 🛠️ Estructura del Proyecto

```
cursorProject/
├── contador.py              # Contador de palabras
├── calculadora_simple.py    # Calculadora simple
├── venv/                    # Entorno virtual (no incluir en git)
└── README.md               # Este archivo
```

## 📝 Notas Técnicas

- El contador de palabras utiliza expresiones regulares (`re.findall`) para identificar palabras usando el patrón `\b\w+\b`, que detecta palabras completas independientemente de los delimitadores (espacios, puntuación, etc.).
- Todas las palabras se convierten a minúsculas para el análisis de frecuencia.
- La calculadora utiliza `float` para los números, permitiendo operaciones con decimales.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Siéntete libre de:

- Reportar bugs
- Sugerir nuevas funcionalidades
- Enviar pull requests

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso libre.
