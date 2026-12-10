import math

print("=== MÓDULO MATH ===")

# Constantes matemáticas
print(f"Pi: {math.pi}")
print(f"Euler: {math.e}")
print(f"Tau: {math.tau}")
print(f"Infinito: {math.inf}")

# Funciones trigonométricas
angulo = 45
radianes = math.radians(angulo)
print(f"\nTrigonométricas:")
print(f"sin({angulo}°): {math.sin(radianes):.3f}")
print(f"cos({angulo}°): {math.cos(radianes):.3f}")
print(f"tan({angulo}°): {math.tan(radianes):.3f}")

# Funciones exponenciales y logarítmicas
print(f"\nExponenciales y logaritmos:")
print(f"e^2: {math.exp(2):.3f}")
print(f"log(100): {math.log(100):.3f}")
print(f"log10(1000): {math.log10(1000):.3f}")

# Funciones de redondeo y valor absoluto
print(f"\nRedondeo y valores:")
print(f"ceil(4.3): {math.ceil(4.3)}")
print(f"floor(4.7): {math.floor(4.7)}")
print(f"sqrt(25): {math.sqrt(25)}")
print(f"factorial(5): {math.factorial(5)}")
