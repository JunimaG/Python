# Versión aún más concisa
def suma_total(numeros):
    return sum(numeros)

def suma(nombre, *numeros):
    return f"{nombre}, la suma es: {sum(numeros)}"

# Uso
print(suma_total([5, 3, 9, 10, 20, 3]))
print(suma("Juan", 5, 3, 9, 10, 20, 3))
