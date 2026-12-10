# Ejemplo que usa múltiples módulos
import math
import random
import statistics

def analizar_numeros():
    """Genera y analiza números aleatorios"""
    numeros = [random.randint(1, 100) for _ in range(20)]
    
    print("=== ANÁLISIS ESTADÍSTICO ===")
    print(f"Números: {numeros}")
    print(f"Estadísticas:")
    print(f"  Count: {len(numeros)}")
    print(f"  Sum: {sum(numeros)}")
    print(f"  Mean: {statistics.mean(numeros):.2f}")
    print(f"  Median: {statistics.median(numeros)}")
    print(f"  Std Dev: {statistics.stdev(numeros):.2f}")
    
    # Usando math para análisis adicional
    print(f"  Geometric Mean: {math.exp(math.log(sum(numeros))/len(numeros)):.2f}")

analizar_numeros()
