# Versión alternativa más simple si se prefiere algo más básico
try:
    numero = input("Dame un número, capitán: ")
    resultado = float(numero) * 2
    print(f"El doble de {numero} es: {resultado}")
except ValueError:
    print("Por favor, ingresa un número válido.")
    