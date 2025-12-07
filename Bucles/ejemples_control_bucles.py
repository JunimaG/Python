# Lista de frutas
frutas = ["banana", "manzana", "ciruela", "pera", "naranja", "granada", "durasno"]
# Cadena de texto
cadena = "Hola Juan"
# Lista de números
numeros = [2, 5, 8, 10]

# Primer bucle: usa CONTINUE para saltar la manzana
print("=== Primer bucle (usando continue) ===")
for fruta in frutas:
    if fruta == 'manzana':
        continue  # Salta a la siguiente iteración sin ejecutar el print
    print(f'Me voy a comer una {fruta}')

# Segundo bucle: usa BREAK para detenerse en la pera
print("\n=== Segundo bucle (usando break) ===")
for fruta in frutas:
    print(f'Me voy a comer una {fruta}')
    if fruta == 'pera':
        break  # Termina el bucle completamente
else:
    # Este else solo se ejecuta si el bucle NO fue interrumpido por break
    print("terminado")

# Tercer bucle: recorre cada carácter de la cadena
print("\n=== Tercer bucle (recorriendo cadena) ===")
for letra in cadena:
    print(letra)

# Comprensión de lista: duplica cada número
print("\n=== Comprensión de lista ===")
numeros_duplicados = list(x*2 for x in numeros)
print(f"Números originales: {numeros}")
print(f"Números duplicados: {numeros_duplicados}")
