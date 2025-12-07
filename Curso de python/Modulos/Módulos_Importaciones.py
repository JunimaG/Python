# Módulo demostrativo de importaciones en Python
# Muestra diferentes formas de importar y usar módulos

# FORMA 1: Importar el módulo completo con un alias
import Módulo_Saludar as ms

# FORMA 2: Importar funciones específicas con aliases personalizados
from Módulo_Saludar import saludar as saludo_normal, saludar_raro as saludo_especial

# =============================================================================
# EJEMPLOS DE USO DE LAS IMPORTACIONES
# =============================================================================

print("=== SALUDOS CON IMPORTACIÓN DE FUNCIONES ESPECÍFICAS ===")
# Usando las funciones importadas directamente con aliases
saludo1 = saludo_normal("Juan Gatica")
saludo2 = saludo_especial("Fran")

print(saludo1)
print(saludo2)

print("\n=== SALUDOS CON MÓDULO COMPLETO ===")
# Usando el módulo completo con alias
saludo3 = ms.saludar("María")
saludo4 = ms.saludar_raro("Carlos")

print(saludo3)
print(saludo4)

# =============================================================================
# ANÁLISIS DEL MÓDULO
# =============================================================================

print("\n=== INFORMACIÓN DEL MÓDULO ===")
# Mostrar todas las propiedades y métodos disponibles en el módulo
print("Propiedades y métodos disponibles en modulo_saludar:")
propiedades = [prop for prop in dir(ms) if not prop.startswith('_')]
print(propiedades)

# Mostrar el nombre del módulo actual
print(f"\nNombre del módulo actual: {__name__}")

# Mostrar el nombre del módulo importado (si está disponible)
if hasattr(ms, '__name__'):
    print(f"Nombre del módulo importado: {ms.__name__}")

# =============================================================================
# EJEMPLO ADICIONAL: VERIFICACIÓN DE TIPOS
# =============================================================================

print("\n=== INFORMACIÓN ADICIONAL ===")
# Verificar los tipos de lo que hemos importado
print(f"Tipo del módulo: {type(ms)}")
print(f"Tipo de saludo_normal: {type(saludo_normal)}")
print(f"Tipo de saludo1: {type(saludo1)}")
