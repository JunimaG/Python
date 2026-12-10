# ============================================================================
# EJEMPLOS BÁSICOS DE VARIABLES
# ============================================================================

# Variables numéricas y operaciones básicas
numero_a = 79
numero_b = 50
resultado_suma = numero_a + numero_b
print(f"La suma de {numero_a} + {numero_b} = {resultado_suma}")

# ============================================================================
# CONVENCIONES DE NOMBRES DE VARIABLES
# ============================================================================

# Variable booleana (usando snake_case - recomendado)
es_activo = True

# DIFERENTES ESTILOS DE NOMBRES:

# 1. CamelCase (menos común en Python)
nombreCompletoDelUsuario = "Lucas Dalton"

# 2. Snake_case (RECOMENDADO en Python - PEP8)
nombre_completo_del_usuario = "Lucas Dalton"

# ============================================================================
# MÉTODOS DE CONCATENACIÓN
# ============================================================================

# Método 1: Concatenación con el operador +
saludo_basico = "Hola " + "¿Cómo estás?"

# Método 2: f-strings (MÁS MODERNO Y EFICIENTE)
saludo_personalizado = f"Hola {nombre_completo_del_usuario}, ¿Cómo estás hoy?"

print(saludo_personalizado)

# ============================================================================
# OPERADORES DE PERTENENCIA
# ============================================================================

texto_ejemplo = "Bienvenido Lucas a nuestro programa"

# Verificar si una subcadena está presente
print(f"'Lucas' está en el texto: {'Lucas' in texto_ejemplo}")  # True
print(f"'Pedro' está en el texto: {'Pedro' in texto_ejemplo}")  # False

# Verificar si una subcadena NO está presente
print(f"'Lucas' no está en el texto: {'Lucas' not in texto_ejemplo}")  # False
print(f"'Pedro' no está en el texto: {'Pedro' not in texto_ejemplo}")  # True

# ============================================================================
# EJEMPLOS ADICIONALES Y BUENAS PRÁCTICAS
# ============================================================================

# Variables con nombres descriptivos
edad_usuario = 25
altura_metros = 1.75
es_estudiante = True
lista_compras = ["manzanas", "pan", "leche"]

# Reasignación de variables
contador = 10
print(f"Valor inicial: {contador}")
contador = 15  # Reasignación
print(f"Valor después de reasignar: {contador}")

# Múltiples asignaciones en una línea
x, y, z = 10, 20, 30
print(f"x = {x}, y = {y}, z = {z}")

# Constantes (convención: MAYÚSCULAS)
PI = 3.14159
VELOCIDAD_LUZ = 299792458

print(f"\n--- RESUMEN ---")
print(f"Nombre: {nombre_completo_del_usuario}")
print(f"¿Es activo?: {es_activo}")
print(f"Saludo: {saludo_personalizado}")
