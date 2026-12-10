# Crea una frase personalizada saludando a una persona.
def crear_frase(nombre, apellido, adjetivo="tonto"):
    
    # Validaciones básicas
    if not nombre or not nombre.strip():
        raise ValueError("El nombre no puede estar vacío")
    if not apellido or not apellido.strip():
        raise ValueError("El apellido no puede estar vacío")
    
    # Capitalizar nombres propios
    nombre = nombre.strip().title()
    apellido = apellido.strip().title()
    adjetivo = adjetivo.strip().lower()
    
    return f"Hola {nombre} {apellido}, sos muy {adjetivo}"

# Ejemplo de uso con validación
try:
    frase_segura = crear_frase("  juan  ", "  gatica  ", "  INTELIGENTE  ")
    print(frase_segura)  # "Hola Juan Gatica, sos muy inteligente"
except ValueError as e:
    print(f"Error: {e}")
    