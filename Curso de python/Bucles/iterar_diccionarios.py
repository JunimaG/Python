# Definición del diccionario
diccionario = {
    "nombre": "Juan",
    "apellido": "Gatica",
    "edad": 23
}

print("=== PRIMER BUCLE - Solo claves ===")
# Iterar solo sobre las claves del diccionario
for key in diccionario:
    print(f"La clave es: {key}")

print("\n=== SEGUNDO BUCLE - Claves y valores (versión 1) ===")
# Iterar sobre items (clave-valor) - versión 1
for datos in diccionario.items():
    key = datos[0]
    value = datos[1]
    print(f"La clave es: {key} y el valor es: {value}")

print("\n=== TERCER BUCLE - Claves y valores (versión 2) ===")
# Versión 2 con desempaquetado directo
for key, value in diccionario.items():
    print(f"La clave es: {key} y el valor es: {value}")

print("\n=== CUARTO BUCLE - Solo valores ===")
# Iterar solo sobre los valores
for value in diccionario.values():
    print(f"El valor es: {value}") 
