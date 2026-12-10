# =============================================================================
# OPERADORES LÓGICOS EN PYTHON
# =============================================================================

print("=" * 50)
print("OPERADOR AND (Y LÓGICO)")
print("=" * 50)

# AND: Devuelve True solo si AMBAS condiciones son True
resultado1 = True and True      # True y True = True
resultado2 = False and True     # False y True = False  
resultado3 = True and False     # True y False = False
resultado4 = False and False    # False y False = False

print(f"True AND True   = {resultado1}")
print(f"False AND True  = {resultado2}")
print(f"True AND False  = {resultado3}")
print(f"False AND False = {resultado4}")

print("\n" + "=" * 50)
print("OPERADOR OR (O LÓGICO)")
print("=" * 50)

# OR: Devuelve True si AL MENOS UNA condición es True
# CORRECCIÓN: En tu código original usaste '&' en lugar de 'or'
resultado5 = True or True       # True o True = True
resultado6 = False or True      # False o True = True
resultado7 = True or False      # True o False = True
resultado8 = False or False     # False o False = False

print(f"True OR True   = {resultado5}")
print(f"False OR True  = {resultado6}")
print(f"True OR False  = {resultado7}")
print(f"False OR False = {resultado8}")

print("\n" + "=" * 50)
print("OPERADOR NOT (NEGACIÓN LÓGICA)")
print("=" * 50)

# NOT: Invierte el valor booleano
resultado9 = not True           # no True = False
resultado10 = not False         # no False = True

print(f"NOT True  = {resultado9}")
print(f"NOT False = {resultado10}")

print("\n" + "=" * 50)
print("EJEMPLOS PRÁCTICOS")
print("=" * 50)

# Ejemplos con condiciones más comprensibles
edad = 25
tiene_licencia = True
tiene_vehiculo = False

# AND práctico
puede_conducir = (edad >= 18) and tiene_licencia
print(f"¿Puede conducir? (edad >= 18 y tiene licencia): {puede_conducir}")

# OR práctico  
puede_transportarse = tiene_vehiculo or tiene_licencia
print(f"¿Puede transportarse? (tiene vehículo o tiene licencia): {puede_transportarse}")

# NOT práctico
no_tiene_vehiculo = not tiene_vehiculo
print(f"¿No tiene vehículo?: {no_tiene_vehiculo}")

# Combinación de operadores
condicion_compleja = (edad >= 18) and tiene_licencia and not tiene_vehiculo
print(f"Condición compleja: {condicion_compleja}")
