# Crea una frase personalizada saludando a una persona.
def crear_frase(nombre, apellido, adjetivo="tonto"):
   
    return f"Hola {nombre} {apellido}, sos muy {adjetivo}"

# Diferentes formas de usar la función:

# 1. Con argumentos posicionales (todos los parámetros)
frase1 = crear_frase("Juan", "Gatica", "inteligente")
print(frase1)

# 2. Con argumentos de palabras clave (keyword arguments)
frase2 = crear_frase(adjetivo="amable", nombre="María", apellido="López")
print(frase2)

# 3. Usando el valor por defecto del adjetivo
frase3 = crear_frase("Carlos", "Pérez")
print(frase3)

# 4. Mezcla de argumentos posicionales y de palabras clave
frase4 = crear_frase("Ana", apellido="Gómez", adjetivo="creativa")
print(frase4)

# Ejemplo adicional mostrando todas las opciones
print("\n--- Todas las frases ---")
frases = [frase1, frase2, frase3, frase4]
for i, frase in enumerate(frases, 1):
    print(f"{i}. {frase}")
