# Listas de ejemplo
animales = ["gato", "perro", "loro", "cocodrilo"]
numeros = [52, 16, 14, 72]

print("=== RECORRIENDO LISTA ANIMALES ===")
# Recorriendo lista animales
for animal in animales:
    print(f'Ahora la variable animal es igual a: {animal}')

print("\n=== RECORRIENDO LISTA NÚMEROS ===")
# Recorriendo lista numeros
for numero in numeros:
    resultado = numero * 10
    print(resultado)

print("\n=== ITERACIÓN PARALELA CON ZIP ===")
# Iterando dos listas del mismo tamaño al mismo tiempo
for animal, numero in zip(animales, numeros):
    print(f"recorriendo lista 1: {animal}")
    print(f"recorriendo lista 2: {numero}")
    print("---")

print("\n=== FORMA NO ÓPTIMA (con range) ===")
# Forma no optima de recorrer una lista con su indice, no funciona con conjuntos
for num in range(len(numeros)):
    print(numeros[num])

print("\n=== FORMA CORRECTA (con enumerate) ===")
# Forma correcta de recorrer una lista con su indice
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]
    print(f'El indice es: {indice} y el valor es: {valor}')

print("\n=== FORMA MÁS ELEGANTE (desempaquetado directo) ===")
# Forma aún más pythonica
for indice, valor in enumerate(numeros):
    print(f'El indice es: {indice} y el valor es: {valor}')

print("\n=== USANDO FOR/ELSE ===")
# Usando el for/else
for numero in numeros:
    print(f'ejecutando el ultimo bucle, valor actual: {numero}')
else:
    print("El bucle terminó")

# Todo lo anterior funciona exactamente igual para tuplas y conjuntos 
print("\n=== EJEMPLO CON TUPLAS ===")
# Ejemplo con tuplas
tupla_animales = ("gato", "perro", "loro", "cocodrilo")
for animal in tupla_animales:
    print(animal)

print("\n=== EJEMPLO CON CONJUNTOS ===")
# Ejemplo con conjuntos
conjunto_numeros = {52, 16, 14, 72}
for numero in conjunto_numeros:
    print(numero)

print("\n=== ITERACIÓN CON BREAK (else no se ejecuta) ===")
# Ejemplo donde el else NO se ejecuta por el break
for numero in numeros:
    if numero == 14:
        print("Número 14 encontrado, interrumpiendo bucle")
        break
    print(f'Valor actual: {numero}')
else:
    print("Este mensaje no aparecerá por el break")
    