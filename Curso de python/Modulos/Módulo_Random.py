import random

print("\n=== MÓDULO RANDOM ===")

# Números aleatorios
print(f"Número entre 0-1: {random.random():.3f}")
print(f"Entero 1-100: {random.randint(1, 100)}")
print(f"Decimal 1.5-9.5: {random.uniform(1.5, 9.5):.3f}")

# Selecciones aleatorias
lista = ['a', 'b', 'c', 'd', 'e']
print(f"\nSelecciones aleatorias:")
print(f"Elemento aleatorio: {random.choice(lista)}")
print(f"Muestra de 3: {random.sample(lista, 3)}")
print(f"Lista mezclada: {random.sample(lista, len(lista))}")

# Distribuciones
print(f"\nDistribuciones:")
print(f"Normal: {random.gauss(0, 1):.3f}")
