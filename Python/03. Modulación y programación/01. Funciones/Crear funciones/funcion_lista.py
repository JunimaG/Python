# Ejercicio 3: Función con lista
# Procesar una lista de calificaciones
def procesar_calificaciones(calificaciones):

    promedio = sum(calificaciones) / len(calificaciones)
    maxima = max(calificaciones)
    minima = min(calificaciones)
    
    return promedio, maxima, minima

# Prueba
notas = [85, 92, 78, 90, 88]
promedio, max_nota, min_nota = procesar_calificaciones(notas)
print(f"\n=== Ejercicio 3: Listas ===")
print(f"Promedio: {promedio}, Máxima: {max_nota}, Mínima: {min_nota}")

# Ejercicio 4: Función con valor por defecto
def saludo_personalizado(nombre, mensaje="Bienvenido/a"):
    """
    EJERCICIO: Función con parámetro por defecto
    Practica: Parámetros opcionales
    """
    return f"{mensaje}, {nombre}!"

# Prueba
print("\n=== Ejercicio 4: Parámetros por defecto ===")
print(saludo_personalizado("Ana"))
print(saludo_personalizado("Luis", "Hola"))
