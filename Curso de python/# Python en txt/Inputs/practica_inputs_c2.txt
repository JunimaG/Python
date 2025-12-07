# Con validación más robusta
def obtener_nombre_usuario():
    """Solicita y valida el nombre de usuario"""
    while True:
        nombre = input("Por favor, ingresa tu nombre de usuario: ").strip()
        
        if not nombre:
            print("Error: El nombre no puede estar vacío.")
            continue
            
        if len(nombre) < 3:
            print("Error: El nombre debe tener al menos 3 caracteres.")
            continue
            
        if not nombre.replace("_", "").isalnum():
            print("Error: Solo se permiten letras, números y guiones bajos.")
            continue
            
        return nombre

# Programa principal
if __name__ == "__main__":
    nombre_usuario = obtener_nombre_usuario()
    print(f'✅ Nombre de usuario registrado: {nombre_usuario}')
    