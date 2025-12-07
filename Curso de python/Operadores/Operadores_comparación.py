# =============================================
# OPERADORES DE COMPARACIÓN EN PYTHON
# =============================================

# Operadores básicos de comparación
print("=== OPERADORES BÁSICOS DE COMPARACIÓN ===")

igual_que = 5 == 6
print(f"5 == 6: {igual_que}")  # False - Verifica igualdad

distinto_que = 5 != 6
print(f"5 != 6: {distinto_que}")  # True - Verifica diferencia

mayor_que = 5 > 6
print(f"5 > 6: {mayor_que}")  # False - Mayor que

menor_que = 5 < 6
print(f"5 < 6: {menor_que}")  # True - Menor que

mayor_o_igual = 5 >= 6
print(f"5 >= 6: {mayor_o_igual}")  # False - Mayor o igual

menor_o_igual = 5 <= 6
print(f"5 <= 6: {menor_o_igual}")  # True - Menor o igual

# =============================================
# CÁLCULOS COMBINADOS
# =============================================
print("\n=== CÁLCULOS COMBINADOS ===")

a = 5
b = 10
c = 20

# Primero realiza la suma (a + b = 15), luego compara con c (15 < 20)
comparacion = a + b < c
print(f"a + b < c → {a} + {b} < {c} → {a + b} < {c} → {comparacion}")

# =============================================
# EJEMPLOS ADICIONALES Y EXPLICACIONES
# =============================================
print("\n=== EJEMPLOS ADICIONALES ===")

# Comparaciones con diferentes tipos de datos
print(f"'hola' == 'hola': {'hola' == 'hola'}")  # True - Strings iguales
print(f"'Hola' == 'hola': {'Hola' == 'hola'}")  # False - Case sensitive
print(f"10 == 10.0: {10 == 10.0}")  # True - Python convierte tipos

# Comparaciones múltiples
x, y, z = 5, 10, 15
comparacion_multiple = x < y < z
print(f"x < y < z → {x} < {y} < {z} → {comparacion_multiple}")

# Uso práctico en condicionales
edad = 18
puede_votar = edad >= 18
print(f"Con {edad} años, ¿puede votar? {puede_votar}")

# Comparación con operadores lógicos
nota = 85
aprobado = nota >= 60 and nota <= 100
print(f"Nota: {nota}, ¿Aprobado? {aprobado}")
