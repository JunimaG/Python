import numpy as np

print("\n=== MÓDULO NUMPY ===")

# Arrays numéricos
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.array([[1, 2, 3], [4, 5, 6]])

print(f"Array 1D: {array1}")
print(f"Array 2D:\n{array2}")

# Operaciones matemáticas
print(f"\nOperaciones:")
print(f"Suma: {np.sum(array1)}")
print(f"Promedio: {np.mean(array1):.2f}")
print(f"Producto: {np.prod(array1)}")
print(f"Array + 10: {array1 + 10}")

# Álgebra lineal
matriz_a = np.array([[1, 2], [3, 4]])
matriz_b = np.array([[5, 6], [7, 8]])

print(f"\nÁlgebra lineal:")
print(f"Multiplicación matrices:\n{np.dot(matriz_a, matriz_b)}")
print(f"Determinante: {np.linalg.det(matriz_a):.2f}")
