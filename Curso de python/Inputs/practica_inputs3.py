# Con manejo de excepciones
def main():
    try:
        # Solicitar nombre
        nombre = input("Nombre de usuario: ").strip()
        
        # Validaciones
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
            
        if len(nombre) < 2:
            raise ValueError("El nombre debe tener al menos 2 caracteres")
        
        # Mostrar resultado
        print(f'👤 Usuario registrado: {nombre}')
        
    except ValueError as e:
        print(f'❌ Error: {e}')
    except KeyboardInterrupt:
        print("\n⚠️ Operación cancelada por el usuario")
    except Exception as e:
        print(f'💥 Error inesperado: {e}')

if __name__ == "__main__":
    main()
    