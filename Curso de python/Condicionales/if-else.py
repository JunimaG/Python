# Asignamos un valor de edad
edad = 23

# Verificamos si la persona es mayor o igual a 18 años
if edad >= 18:
    # Si es mayor de edad, puede pasar
    print("Podes pasar.")  
else:
    # Si es menor de edad, no puede pasar
    print("No podes pasar.")  
    
# Esta línea se ejecuta siempre, independientemente de la condición anterior
print("No formo parte de ninguna condicion.")

# Definimos la contraseña correcta almacenada en el sistema
contraceña_almacenada = "1GqQfwRh0wnYjj8j"
# Definimos la contraseña que el usuario ha escrito
contraceña_escrita = "1GqQfwRh0wnYjj8j"

# Comparamos si ambas contraseñas son iguales
if contraceña_almacenada == contraceña_escrita:
    # Si coinciden, inicia sesión
    print("INICIANDO SESIÓN...")  
else:
    # Si no coinciden, muestra error
    print("CONTRACEÑA EQUIVOCADA, INTENTE DE NUEVO.")  
    