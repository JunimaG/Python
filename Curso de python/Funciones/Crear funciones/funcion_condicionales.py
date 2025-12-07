# Ejercicio 1: Función con condicionales
# Crear una función que determine una profesión basada en el género.
def mostrar_profesion(nombre, genero):
    genero = genero.lower()
    
    if genero == "mujer":
        profesion = "Científica"
    elif genero == "hombre":
        profesion = "Ingeniero"
    else:
        profesion = "increible"
    
    print(f"{nombre} es un/una {profesion}")

# Probando la función
print("=== Ejercicio 1: Función con condicionales ===")
mostrar_profesion("Camila", "mujer")
mostrar_profesion("Juan", "hombre")
mostrar_profesion("Fran", "no binario")
