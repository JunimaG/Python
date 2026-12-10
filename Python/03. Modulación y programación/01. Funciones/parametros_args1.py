# Versión mejorada - más eficiente y legible
def suma_total(numeros):
    """Calcula la suma total de una lista de números."""
    return sum(numeros)  # Eliminamos el unpacking innecesario

# Versión con type hints (Python 3.5+)
def suma_total_mejorada(numeros: list[int | float]) -> int | float:
    """Calcula la suma total de una lista de números con type hints."""
    return sum(numeros)

# Versión con *args mejorada
def suma(nombre: str, *numeros: int | float) -> str:
    """Retorna un mensaje personalizado con la suma de números."""
    return f"{nombre}, la suma de tus números es: {sum(numeros)}"

# Ejemplos de uso
if __name__ == "__main__":
    # Prueba de la primera función
    numeros = [5, 3, 9, 10, 20, 3]
    resultado1 = suma_total(numeros)
    print(f"Suma total: {resultado1}")
    
    # Prueba de la función con *args
    resultado2 = suma("Juan", 5, 3, 9, 10, 20, 3)
    print(resultado2)
    
    # Versión más flexible que acepta cualquier iterable
    tupla_numeros = (5, 3, 9, 10, 20, 3)
    resultado3 = suma_total(tupla_numeros)
    print(f"Suma de tupla: {resultado3}")
