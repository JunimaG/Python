# =========================================
# ESTRUCTURAS DE DATOS COMPUESTAS EN PYTHON
# =========================================

# ==================== LISTA ====================
# - Ordenada y mutable (se puede modificar)
# - Permite elementos duplicados
# - Se accede por índice
lista = ["Lucas Dalton", "Soy Dalton", True, 1.85]
print(f"Lista original: {lista}")

# Modificar elemento por índice (VÁLIDO)
lista[3] = "Maquinola"
print(f"Lista modificada: {lista}")

# Agregar nuevo elemento
lista.append("Nuevo elemento")
print(f"Lista con elemento agregado: {lista}")

# ==================== TUPLA ====================
# - Ordenada e INMUTABLE (no se puede modificar)
# - Permite elementos duplicados
# - Más eficiente en memoria que las listas
tupla = ("Lucas Dalton", "Soy Dalton", True, 1.85, "Soy Dalton")
print(f"\nTupla: {tupla}")

# Acceder a elemento por índice (VÁLIDO)
print(f"Primer elemento de la tupla: {tupla[0]}")

# Esto generaría ERROR (las tuplas son inmutables):
# tupla[3] = "Maquinola"  # TypeError: 'tuple' object does not support item assignment

# ==================== CONJUNTO (SET) ====================
# - NO ordenado y mutable
# - NO permite elementos duplicados (los elimina automáticamente)
# - NO se accede por índice
conjunto = {"Lucas Dalton", "Soy Dalton", True, 1.85, "Soy Dalton"}  # "Soy Dalton" duplicado se elimina
print(f"\nConjunto: {conjunto}")  # El orden puede variar

# Agregar elemento al conjunto
conjunto.add("Nuevo elemento")
print(f"Conjunto con elemento agregado: {conjunto}")

# Verificar si un elemento existe en el conjunto
print(f"¿Existe 'Lucas Dalton' en el conjunto? {'Lucas Dalton' in conjunto}")

# Esto generaría ERROR (los conjuntos no permiten acceso por índice):
# print(conjunto[0])  # TypeError: 'set' object is not subscriptable

# ==================== DICCIONARIO ====================
# - Pares clave-valor (key-value)
# - Ordenado (desde Python 3.7+) y mutable
# - Claves únicas (no duplicadas)
diccionario = {
    'nombre': "Juan",
    'apellido': "Gatica",
    'altura': 1.60,  # Cambié a número para poder operar matemáticamente
    'estado_emocional': True,
    'edad': 30
}

print(f"\nDiccionario: {diccionario}")

# Acceder a valor por clave
print(f"Altura: {diccionario['altura']} metros")

# Operación matemática con valor del diccionario
print(f"El doble de la altura es: {diccionario['altura'] * 2}")

# Modificar valor existente
diccionario['altura'] = 1.65
print(f"Altura modificada: {diccionario['altura']}")

# Agregar nueva clave-valor
diccionario['ciudad'] = "Madrid"
print(f"Diccionario actualizado: {diccionario}")

# ==================== RESUMEN COMPARATIVO ====================
print("\n" + "="*50)
print("RESUMEN DE ESTRUCTURAS DE DATOS:")
print("="*50)
print(f"Lista:    Ordenada, mutable, permite duplicados")
print(f"Tupla:    Ordenada, INMUTABLE, permite duplicados")  
print(f"Conjunto: NO ordenado, mutable, NO permite duplicados")
print(f"Dict:     Key-Value, ordenado, mutable, claves únicas")
