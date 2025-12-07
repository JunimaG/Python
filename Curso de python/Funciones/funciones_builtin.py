# Lista de números de ejemplo
numeros = [4, 7, 1, 42, 15]

print("=== ANÁLISIS DE LA LISTA ===")
print(f"Lista original: {numeros}")

# Encontrando el número mayor de una lista
numero_mas_alto = max(numeros)
print(f"Número más alto: {numero_mas_alto}")

# Encontrando el número menor de una lista
numero_mas_bajo = min(numeros)
print(f"Número más bajo: {numero_mas_bajo}")

# Suma de todos los valores de un iterable
suma_total = sum(numeros)
print(f"Suma total: {suma_total}")

# Cálculo del promedio
promedio = sum(numeros) / len(numeros)
print(f"Promedio: {promedio:.2f}")

print("\n=== OPERACIONES CON NÚMEROS DECIMALES ===")
# Redondeando a 2 decimales
numero_decimal = 12.345678
numero_redondeado = round(numero_decimal, 2)
print(f"Número original: {numero_decimal}")
print(f"Número redondeado a 2 decimales: {numero_redondeado}")

# Redondeo con diferentes precisiones
print(f"Redondeo a 0 decimales: {round(numero_decimal)}")
print(f"Redondeo a 3 decimales: {round(numero_decimal, 3)}")

print("\n=== FUNCIÓN BOOL() ===")
# La función bool() retorna:
# False -> 0, vacío, None, False
# True -> distinto a 0, True, cadenas no vacías, datos no vacíos

# Ejemplos que retornan False
print("Ejemplos que retornan False:")
print(f"bool(0) = {bool(0)}")
print(f"bool('') = {bool('')}")
print(f"bool([]) = {bool([])}")
print(f"bool(None) = {bool(None)}")

# Ejemplos que retornan True
print("\nEjemplos que retornan True:")
print(f"bool('dfjsdgjsc') = {bool('dfjsdgjsc')}")
print(f"bool(15) = {bool(15)}")
print(f"bool([1, 2, 3]) = {bool([1, 2, 3])}")
print(f"bool('Hola') = {bool('Hola')}")

print("\n=== FUNCIÓN ALL() ===")
# all() retorna True si TODOS los valores son verdaderos
# Ejemplos con all()
lista1 = [0, "True", [344, 23]]  # Contiene un 0 (False)
lista2 = [1, "Texto", [344, 23], True]  # Todos son True
lista3 = []  # Lista vacía - all() retorna True para listas vacías

print(f"all([0, 'True', [344,23]]) = {all([0, 'True', [344,23]])}")
print(f"all([1, 'Texto', [344,23], True]) = {all([1, 'Texto', [344,23], True])}")
print(f"all([]) = {all([])}")  # Lista vacía retorna True

# Ejemplos adicionales con all()
print(f"all([True, True, True]) = {all([True, True, True])}")
print(f"all([True, False, True]) = {all([True, False, True])}")

print("\n=== FUNCIÓN ANY() ===")
# any() retorna True si ALGÚN valor es verdadero (complemento de all())
print(f"any([0, 'True', [344,23]]) = {any([0, 'True', [344,23]])}")
print(f"any([0, '', []]) = {any([0, '', []])}")  # Todos son False
print(f"any([]) = {any([])}")  # Lista vacía retorna False

print("\n=== RESUMEN FINAL ===")
print(f"Lista analizada: {numeros}")
print(f"Máximo: {numero_mas_alto}, Mínimo: {numero_mas_bajo}")
print(f"Suma: {suma_total}, Promedio: {promedio:.2f}")
