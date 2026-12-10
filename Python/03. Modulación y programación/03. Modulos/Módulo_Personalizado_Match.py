# mi_modulo_matematicas.py
"""
Módulo personalizado de funciones matemáticas
"""

def es_primo(n):
    """Verifica si un número es primo"""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    """Genera los primeros n números de Fibonacci"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib

def area_circulo(radio):
    """Calcula el área de un círculo"""
    import math
    return math.pi * radio ** 2

# Uso del módulo personalizado
if __name__ == "__main__":
    print("=== MÓDULO PERSONALIZADO ===")
    print(f"¿17 es primo? {es_primo(17)}")
    print(f"Fibonacci(10): {fibonacci(10)}")
    print(f"Área círculo radio 5: {area_circulo(5):.2f}")
    