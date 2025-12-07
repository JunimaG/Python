# =============================================================================
# OPERACIONES BÁSICAS
# =============================================================================

# Suma y resta (+ y -)
suma = 12 + 5
resta = 12 - 5

# Multiplicación y división (* y /)
multiplicacion = 12 * 5
division = 12 / 5   # Siempre devuelve un float (número decimal)

# =============================================================================
# OPERACIONES AVANZADAS
# =============================================================================

# Potenciación (**)
exponente = 12 ** 5  # 12 elevado a la 5

# División entera o división baja (//)
# Redondea hacia abajo al entero más cercano
division_entera = 12 // 5

# Módulo o resto (%)
# Devuelve el resto de una división
resto = 12 % 5

# =============================================================================
# VERIFICACIÓN DE TIPOS DE DATOS
# =============================================================================

# type() nos devuelve el tipo de dato
tipo_suma = type(suma)
tipo_division = type(division)
tipo_division_entera = type(division_entera)

# =============================================================================
# PRESENTACIÓN DE RESULTADOS
# =============================================================================

print("=" * 50)
print("RESULTADOS DE LAS OPERACIONES MATEMÁTICAS")
print("=" * 50)

print(f"\n1. SUMA: 12 + 5 = {suma}")
print(f"   Tipo de dato: {tipo_suma}")

print(f"\n2. RESTA: 12 - 5 = {resta}")
print(f"   Tipo de dato: {type(resta)}")

print(f"\n3. MULTIPLICACIÓN: 12 * 5 = {multiplicacion}")
print(f"   Tipo de dato: {type(multiplicacion)}")

print(f"\n4. DIVISIÓN: 12 / 5 = {division}")
print(f"   Tipo de dato: {tipo_division}")

print(f"\n5. POTENCIACIÓN: 12 ** 5 = {exponente}")
print(f"   Tipo de dato: {type(exponente)}")

print(f"\n6. DIVISIÓN ENTERA: 12 // 5 = {division_entera}")
print(f"   Tipo de dato: {tipo_division_entera}")
print(f"   Explicación: 12 dividido 5 = 2.4, pero // redondea a 2")

print(f"\n7. MÓDULO: 12 % 5 = {resto}")
print(f"   Tipo de dato: {type(resto)}")
print(f"   Explicación: El resto de dividir 12 entre 5 es {resto}")

print(f"\n8. COMPROBACIÓN: (5 * {division_entera}) + {resto} = {5 * division_entera + resto}")

print("\n" + "=" * 50)
