# =================================
# TIPOS DE DATOS BÁSICOS EN PYTHON
# =================================

# ==========================
# STRINGS (Cadenas de texto)
# ==========================

# String simple en una línea
nombre = "Juan"
apellido = 'Gatica'

# String con comillas triples para múltiples líneas
datos_personales = """Tus datos son:
Nombre: Juan
Apellido: Gatica"""

# Alternativa con comillas simples triples
datos_alternativos = '''Tus datos son:
Nombre: Juan
Apellido: Gatica'''

# =======
# NÚMEROS
# =======

# INT (Números enteros)
edad = 40
año_nacimiento = 1984

# FLOAT (Números con punto decimal)
estatura = 1.75
peso = 70.5
temperatura = 36.6

# ===========================
# BOOLEANOS (Valores lógicos)
# ===========================
es_mayor_de_edad = True
tiene_licencia = False
es_estudiante = True

# ===========================================
# EJEMPLO PRÁCTICO COMBINANDO TODOS LOS TIPOS
# ===========================================

print("=== INFORMACIÓN PERSONAL ===")
print(datos_personales)
print(f"Edad: {edad} años")
print(f"Estatura: {estatura} metros")
print(f"Es mayor de edad: {es_mayor_de_edad}")
print(f"Tiene licencia: {tiene_licencia}")

# ==============================
# VERIFICACIÓN DE TIPOS DE DATOS
# ==============================
print("\n=== VERIFICACIÓN DE TIPOS ===")
print(f"Tipo de 'nombre': {type(nombre)}")
print(f"Tipo de 'edad': {type(edad)}")
print(f"Tipo de 'estatura': {type(estatura)}")
print(f"Tipo de 'es_mayor_de_edad': {type(es_mayor_de_edad)}")

# ===================
# OPERACIONES BÁSICAS
# ===================
print("\n=== OPERACIONES BÁSICAS ===")
suma_edades = edad + 5
print(f"Edad en 5 años: {suma_edades}")

nombre_completo = nombre + " " + apellido
print(f"Nombre completo: {nombre_completo}")

# ======================
# CONVERSIÓN ENTRE TIPOS
# ======================
print("\n=== CONVERSIÓN DE TIPOS ===")
edad_texto = str(edad)
print(f"Edad como texto: '{edad_texto}' (tipo: {type(edad_texto)})")

numero_flotante = float(edad)
print(f"Edad como float: {numero_flotante} (tipo: {type(numero_flotante)})")
