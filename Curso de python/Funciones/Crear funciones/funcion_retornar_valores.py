# Ejercicio 2: Función que retorna valores
# Crear una función que genere una contraseña a partir de un número.
def crear_contraseña(numero):
    
    caracteres = "abcdefghij"
    numero_str = str(numero)
    primer_digito = int(numero_str[0])
    
    # Cálculo de posiciones para los caracteres
    c1 = primer_digito - 2
    c2 = primer_digito
    c3 = primer_digito - 5
    
    contraseña = f"{caracteres[c1]}{caracteres[c2]}{caracteres[c3]}{primer_digito * 2}"
    
    return contraseña, primer_digito

# Probando la función
print("\n=== Ejercicio 2: Función con return ===")
password, num_base = crear_contraseña(398)
print(f"Contraseña generada: {password}")
print(f"Número base: {num_base}")

# Más pruebas
password2, num_base2 = crear_contraseña(542)
print(f"Otra contraseña: {password2} (base: {num_base2})")
