# Lista de números más descriptiva
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# MEJORA 1: Función lambda con nombre más descriptivo
duplicar = lambda x: x * 2

# MEJORA 2: Aplicar la función lambda a todos los elementos
numeros_duplicados = list(map(duplicar, numeros))
print(f"Números duplicados: {numeros_duplicados}")

# MEJORA 3: Filtrar números pares con lambda y nombre más claro
es_par = lambda x: x % 2 == 0
numeros_pares = list(filter(es_par, numeros))
print(f"Números pares: {numeros_pares}")

# MEJORA 4: Alternativa más eficiente usando list comprehension
numeros_pares_v2 = [x for x in numeros if x % 2 == 0]
print(f"Números pares (list comprehension): {numeros_pares_v2}")

# MEJORA 5: Combinar ambas operaciones (duplicar y filtrar pares)
numeros_pares_duplicados = [x * 2 for x in numeros if x % 2 == 0]
print(f"Números pares duplicados: {numeros_pares_duplicados}")

# MEJORA 6: Función reutilizable para verificar paridad
def es_par(numero):
    """Retorna True si el número es par, False en caso contrario."""
    return numero % 2 == 0

# Usando la función definida
numeros_pares_funcion = list(filter(es_par, numeros))
print(f"Números pares (con función): {numeros_pares_funcion}")
