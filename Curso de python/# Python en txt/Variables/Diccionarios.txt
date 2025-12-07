# =============================================================================
# 1. Creando diccionarios con dict() y argumentos clave=valor
# =============================================================================
print("=== Método 1: dict() con argumentos clave=valor ===")
diccionario1 = dict(nombre="Juan", apellido="Gatica", edad=25)
print(f"diccionario1: {diccionario1}")
# Explicación: 
# - dict() permite crear diccionarios usando sintaxis de argumentos clave=valor
# - Las claves se convierten automáticamente en strings
# - No se pueden usar espacios en los nombres de las claves con este método

# =============================================================================
# 2. Usando frozenset como clave (las listas normales NO pueden ser claves)
# =============================================================================
print("\n=== Método 2: frozenset como clave ===")
# Las listas normales NO pueden ser claves porque son mutables
# diccionario_erroneo = {["Juan", "Lindo"]: "increible"}  # ¡Esto daría error!

# Usamos frozenset (conjunto inmutable) que SÍ puede ser clave
diccionario2 = {frozenset(["Juan", "Lindo"]): "increible"}
print(f"diccionario2: {diccionario2}")
# Explicación:
# - Solo objetos inmutables pueden ser claves de diccionario
# - frozenset crea un conjunto inmutable que puede usarse como clave
# - Las listas, sets y diccionarios normales NO pueden ser claves

# =============================================================================
# 3. Creando diccionarios con fromkeys() - valor por defecto: None
# =============================================================================
print("\n=== Método 3: fromkeys() con valor None ===")
diccionario3 = dict.fromkeys(["nombre", "apellido", "edad"])
print(f"diccionario3: {diccionario3}")
# Explicación:
# - fromkeys(iterable) crea un diccionario con las claves del iterable
# - Todos los valores se establecen en None por defecto

# =============================================================================
# 4. Creando diccionarios con fromkeys() - valor personalizado
# =============================================================================
print("\n=== Método 4: fromkeys() con valor personalizado ===")
diccionario4 = dict.fromkeys(["nombre", "apellido", "edad"], "no se")
print(f"diccionario4: {diccionario4}")
# Explicación:
# - fromkeys(iterable, valor) establece el mismo valor para todas las claves
# - Útil cuando quieres inicializar múltiples claves con el mismo valor

# =============================================================================
# 5. Métodos adicionales para crear diccionarios
# =============================================================================
print("\n=== Métodos adicionales ===")

# Método 5: Sintaxis literal (la más común)
diccionario5 = {"nombre": "Juan", "apellido": "Gatica"}
print(f"diccionario5 (literal): {diccionario5}")

# Método 6: Con comprensión de diccionarios
diccionario6 = {f"clave_{i}": f"valor_{i}" for i in range(3)}
print(f"diccionario6 (comprensión): {diccionario6}")

# =============================================================================
# RESUMEN DE LOS MÉTODOS
# =============================================================================
print("\n" + "="*50)
print("RESUMEN DE MÉTODOS PARA CREAR DICCIONARIOS")
print("="*50)
print("1. dict(clave=valor)     → Sintaxis con argumentos")
print("2. {clave: valor}        → Sintaxis literal (más común)")
print("3. fromkeys(iterable)    → Todas las claves con valor None")
print("4. fromkeys(iter, valor) → Todas las claves con mismo valor")
print("5. Comprensión           → {k:v for...} para creación dinámica")
print("\nNOTA: Las claves deben ser INMUTABLES (strings, números, tuplas, frozenset)")
