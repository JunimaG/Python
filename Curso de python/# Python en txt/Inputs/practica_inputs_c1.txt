# Solicitar nombre de usuario con validación básica
nombre = input("Por favor, ingresa tu nombre de usuario: ").strip()

# Verificar que no esté vacío
if nombre:
    print(f'El nombre de usuario es: {nombre}')
else:
    print("Error: No ingresaste ningún nombre.")
