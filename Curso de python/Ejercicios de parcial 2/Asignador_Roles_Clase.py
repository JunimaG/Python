# Alumno es profesor
# Alumno es asistente
# A) Pedir la edad de los compañeros que vinieron hoy a clase y ordenar los datos de menor a mayor.
# B) El mayor es el profesor y el menor el asistente: ¿Quien es quien?

# Falto el profe y los alumnos van a armar la clase.

def obtener_compañeros(cantidad_compañeros):
    # Obtiene la lista de compañeros y determina quién será el profesor y asistente
    
    # Validación de entrada
    if cantidad_compañeros <= 0:
        raise ValueError("La cantidad de compañeros debe ser mayor a 0")
    
    compañeros = []
    
    print(f"\n--- Ingresando datos de {cantidad_compañeros} compañeros ---")
    
    for i in range(cantidad_compañeros):
        print(f"\nCompañero {i + 1}:")
        
        # Entrada de datos con validación
        while True:
            nombre = input("Ingrese el nombre del compañero: ").strip()
            if nombre:
                break
            print("❌ El nombre no puede estar vacío")
        
        while True:
            try:
                edad = int(input("Ingrese la edad del compañero: "))
                if edad > 0:
                    break
                print("❌ La edad debe ser un número positivo")
            except ValueError:
                print("❌ Por favor, ingrese un número válido para la edad")
        
        compañero = (nombre, edad)
        compañeros.append(compañero)
    
    # Ordenar por edad (de menor a mayor)
    compañeros.sort(key=lambda x: x[1])
    
    # Mostrar lista ordenada
    print("\n--- Lista de compañeros ordenada por edad ---")
    for i, (nombre, edad) in enumerate(compañeros, 1):
        print(f"{i}. {nombre}: {edad} años")
    
    # Determinar roles
    asistente = compañeros[0][0]  # El más joven (primero en la lista ordenada)
    profesor = compañeros[-1][0]  # El mayor (último en la lista ordenada)
    
    return asistente, profesor


def main():
    """Función principal del programa"""
    print("🚀 Sistema de asignación de roles para la clase")
    print("=" * 50)
    
    try:
        # Solicitar cantidad de compañeros
        while True:
            try:
                cantidad = int(input("\n¿Cuántos compañeros hay hoy en clase? "))
                if cantidad > 0:
                    break
                print("❌ La cantidad debe ser mayor a 0")
            except ValueError:
                print("❌ Por favor, ingrese un número válido")
        
        # Obtener roles
        asistente, profesor = obtener_compañeros(cantidad)
        
        # Mostrar resultados
        print("\n" + "=" * 50)
        print("🎯 RESULTADOS:")
        print(f"👨‍🏫 El profesor será: {profesor}")
        print(f"👨‍🎓 El asistente será: {asistente}")
        print("=" * 50)
        
    except KeyboardInterrupt:
        print("\n\n❌ Programa interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error: {e}")


# Ejecutar el programa
if __name__ == "__main__":
    main()
    