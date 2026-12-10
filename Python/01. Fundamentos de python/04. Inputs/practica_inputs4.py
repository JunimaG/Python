# Orientado a objetos
class Usuario:
    def __init__(self, nombre):
        self.nombre = self.validar_nombre(nombre)
    
    @staticmethod
    def validar_nombre(nombre):
        nombre = nombre.strip()
        
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        
        if len(nombre) < 2:
            raise ValueError("El nombre debe tener al menos 2 caracteres.")
            
        if not all(c.isalnum() or c in ['_', '-'] for c in nombre):
            raise ValueError("Solo se permiten letras, números, guiones y guiones bajos.")
            
        return nombre
    
    def __str__(self):
        return f"Usuario: {self.nombre}"

# Programa principal
if __name__ == "__main__":
    try:
        nombre_input = input("Ingresa tu nombre de usuario: ")
        usuario = Usuario(nombre_input)
        print(f'✅ {usuario}')
        
    except ValueError as e:
        print(f'❌ {e}')
        