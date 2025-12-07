def main():
    try:
        # Pedir un número al usuario
        numero = input("Dame un número, capitán: ")
        
        # Convertir a float y multiplicar por 2
        resultado = float(numero) * 2
        
        # Mostrar el resultado formateado
        print(f"El doble de {numero} es: {resultado}")
        
        # Versión adicional con entero si es un número entero
        if numero.isdigit() or (numero[0] == '-' and numero[1:].isdigit()):
            resultado_entero = int(numero) * 2
            print(f"Como entero sería: {resultado_entero}")
            
    except ValueError:
        print("¡Error! Eso no parece un número válido, capitán.")
    except Exception as e:
        print(f"¡Error inesperado! {e}")

if __name__ == "__main__":
    main()
    