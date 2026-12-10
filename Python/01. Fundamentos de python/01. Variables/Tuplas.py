# =============================================================================
# DIFERENTES FORMAS DE CREAR TUPLAS EN PYTHON
# =============================================================================

# Método 1: Crear tupla a partir de una lista usando tuple()
print("=== MÉTODO 1: Usando tuple() ===")
tupla_desde_lista = tuple(["Python", "Java", "JavaScript"])
print(f"Tupla desde lista: {tupla_desde_lista}")
print(f"Tipo de dato: {type(tupla_desde_lista)}")
print()

# Método 2: Crear tupla directamente con paréntesis (forma más común)
print("=== MÉTODO 2: Con paréntesis ===")
tupla_con_parentesis = ("Manzana", "Banana", "Naranja")
print(f"Tupla con paréntesis: {tupla_con_parentesis}")
print(f"Tipo de dato: {type(tupla_con_parentesis)}")
print()

# Método 3: Crear tupla sin paréntesis (tupla por empaquetado)
print("=== MÉTODO 3: Sin paréntesis (empaquetado) ===")
tupla_sin_parentesis = "Rojo", "Verde", "Azul"
print(f"Tupla sin paréntesis: {tupla_sin_parentesis}")
print(f"Tipo de dato: {type(tupla_sin_parentesis)}")
print()

# Método 4: Crear tupla de un solo elemento (¡OJO con la coma!)
print("=== MÉTODO 4: Tupla de un solo elemento ===")
# INCORRECTO - esto crea un string, no una tupla
no_es_tupla = ("Solo elemento")
print(f"Sin coma: '{no_es_tupla}' - Tipo: {type(no_es_tupla)}")

# CORRECTO - la coma al final indica que es una tupla
si_es_tupla = ("Solo elemento",)
print(f"Con coma: {si_es_tupla} - Tipo: {type(si_es_tupla)}")

# También funciona sin paréntesis
tupla_un_elemento = "Único",
print(f"Sin paréntesis con coma: {tupla_un_elemento} - Tipo: {type(tupla_un_elemento)}")
print()

# Método 5: Tupla vacía
print("=== MÉTODO 5: Tupla vacía ===")
tupla_vacia = ()
print(f"Tupla vacía: {tupla_vacia}")
print(f"Tipo de dato: {type(tupla_vacia)}")

# O usando tuple() sin argumentos
tupla_vacia2 = tuple()
print(f"Tupla vacía con tuple(): {tupla_vacia2}")
print()

# =============================================================================
# CARACTERÍSTICAS IMPORTANTES DE LAS TUPLAS
# =============================================================================
print("=== CARACTERÍSTICAS DE LAS TUPLAS ===")

# 1. Las tuplas son INMUTABLES
mi_tupla = (1, 2, 3)
print(f"Tupla original: {mi_tupla}")

# Esto generaría un error:
# mi_tupla[0] = 10  # TypeError: 'tuple' object does not support item assignment

# Pero podemos crear una nueva tupla
nueva_tupla = mi_tupla + (4, 5)
print(f"Nueva tupla: {nueva_tupla}")
print()

# 2. Acceso a elementos
print("=== ACCESO A ELEMENTOS ===")
colores = ("Rojo", "Verde", "Azul", "Amarillo", "Morado")
print(f"Primer elemento: {colores[0]}")
print(f"Último elemento: {colores[-1]}")
print(f"Slice [1:3]: {colores[1:3]}")
print()

# 3. Desempaquetado de tuplas
print("=== DESEMPAQUETADO ===")
coordenadas = (10, 20, 30)
x, y, z = coordenadas
print(f"Coordenadas: {coordenadas}")
print(f"x = {x}, y = {y}, z = {z}")

# Útil para intercambiar valores
a, b = 5, 10
print(f"Antes: a = {a}, b = {b}")
a, b = b, a  # Intercambio usando tuplas
print(f"Después: a = {a}, b = {b}")
print()

# =============================================================================
# VENTAJAS DE USAR TUPLAS
# =============================================================================
print("=== VENTAJAS DE LAS TUPLAS ===")
print("1. Más eficientes en memoria que las listas")
print("2. Protegen los datos contra modificaciones accidentales")
print("3. Pueden usarse como claves en diccionarios")
print("4. Útiles para retornar múltiples valores desde funciones")

# Ejemplo: tupla como clave de diccionario
coordenada_punto = (4, 7)
puntos = {coordenada_punto: "Punto A"}
print(f"Diccionario con tupla como clave: {puntos}")
