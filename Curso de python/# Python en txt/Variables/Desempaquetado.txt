# =============================================================================
# EJEMPLO DE DESEMPAQUETADO EN PYTHON
# =============================================================================

# Creamos estructuras de datos
datos_en_tupla = ("Lucas", "Juan", 500)
datos_en_lista = ["Lucas", "Juan", 500]

# =============================================================================
# DESEMPAQUETADO BÁSICO
# =============================================================================
print("=== DESEMPAQUETADO BÁSICO ===")
nombre, apellido, numero = datos_en_lista

print(f"Nombre: {nombre}")
print(f"Apellido: {apellido}")
print(f"Número: {numero}")
print()

# =============================================================================
# DESEMPAQUETADO CON DIFERENTES ESTRUCTURAS
# =============================================================================
print("=== DESEMPAQUETADO CON TUPLA ===")
nombre_t, apellido_t, numero_t = datos_en_tupla
print(f"Desde tupla - Nombre: {nombre_t}, Apellido: {apellido_t}, Número: {numero_t}")

print("\n=== DESEMPAQUETADO CON LISTA ===")
nombre_l, apellido_l, numero_l = datos_en_lista
print(f"Desde lista - Nombre: {nombre_l}, Apellido: {apellido_l}, Número: {numero_l}")
print()

# =============================================================================
# TÉCNICAS AVANZADAS DE DESEMPAQUETADO
# =============================================================================
print("=== TÉCNICAS AVANZADAS ===")

# 1. Desempaquetado parcial con *
datos_extendidos = ["Lucas", "Juan", "Pérez", 500, "Programador", "Madrid"]
nombre, apellido, *informacion_extra = datos_extendidos
print(f"Nombre: {nombre}")
print(f"Apellido: {apellido}")
print(f"Información extra: {informacion_extra}")

# 2. Desempaquetado ignorando elementos
_, apellido, numero = datos_en_lista
print(f"\nIgnorando nombre - Apellido: {apellido}, Número: {numero}")

# 3. Desempaquetado con rangos
primero, *medio, ultimo = [1, 2, 3, 4, 5, 6]
print(f"\nPrimero: {primero}, Medio: {medio}, Último: {ultimo}")

# =============================================================================
# DESEMPAQUETADO EN FUNCIONES
# =============================================================================
print("\n=== DESEMPAQUETADO EN FUNCIONES ===")

def mostrar_info(nombre, apellido, edad):
    return f"{nombre} {apellido} tiene {edad} años"

# Desempaquetado al llamar la función
datos_persona = ["Ana", "García", 25]
print(mostrar_info(*datos_persona))

# =============================================================================
# DESEMPAQUETADO DE DICCIONARIOS
# =============================================================================
print("\n=== DESEMPAQUETADO DE DICCIONARIOS ===")

persona = {
    "nombre": "Carlos",
    "apellido": "López", 
    "edad": 30
}

# Desempaquetado con **
def mostrar_persona(nombre, apellido, edad):
    print(f"Diccionario - {nombre} {apellido}, {edad} años")

mostrar_persona(**persona)

# =============================================================================
# BUENAS PRÁCTICAS Y ERRORES COMUNES
# =============================================================================
print("\n=== BUENAS PRÁCTICAS ===")

# ✅ CORRECTO - Número de variables coincide con elementos
a, b, c = [1, 2, 3]

# ❌ ERROR - No coinciden el número de elementos
try:
    x, y = [1, 2, 3]
except ValueError as e:
    print(f"Error esperado: {e}")

# ✅ SOLUCIÓN - Usar * para capturar excedentes
x, y, *resto = [1, 2, 3, 4, 5]
print(f"x: {x}, y: {y}, resto: {resto}")
