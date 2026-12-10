# =============================================
# DEMOSTRACIÓN DE MÉTODOS PARA MANIPULAR CADENAS
# =============================================

# Cadenas de ejemplo para las operaciones
cadena1 = "Hola soy Juan"
cadena2 = "Bienvenido Juan"

print("=== CONVERSIÓN DE MAYÚSCULAS/MINÚSCULAS ===")

# Convierte toda la cadena a mayúsculas
mayusculas = cadena1.upper()
print(f"upper(): '{cadena1}' -> '{mayusculas}'")

# Convierte toda la cadena a minúsculas
minusculas = cadena1.lower()
print(f"lower(): '{cadena1}' -> '{minusculas}'")

# Convierte solo la primera letra a mayúscula
primera_letra_mayuscula = cadena1.capitalize()
print(f"capitalize(): '{cadena1}' -> '{primera_letra_mayuscula}'")

# Convierte la primera letra de cada palabra a mayúscula
titulo = cadena1.title()
print(f"title(): '{cadena1}' -> '{titulo}'")

print("\n=== BÚSQUEDA EN CADENAS ===")

# Busca una subcadena y devuelve la posición (o -1 si no encuentra)
busqueda_find = cadena1.find("Juan")
print(f"find('Juan'): Posición = {busqueda_find}")

# Busca una subcadena desde el final
busqueda_rfind = cadena1.rfind("o")
print(f"rfind('o'): Última posición = {busqueda_rfind}")

# Busca una subcadena (lanza excepción si no encuentra)
try:
    busqueda_index = cadena1.index("Juan")
    print(f"index('Juan'): Posición = {busqueda_index}")
except ValueError:
    print("index('Juan'): Subcadena no encontrada")

print("\n=== VERIFICACIÓN DE TIPO DE CARACTERES ===")

# Verifica si todos los caracteres son numéricos
cadena_numerica = "12345"
es_numerico = cadena_numerica.isnumeric()
print(f"isnumeric() en '{cadena_numerica}': {es_numerico}")

# Verifica si todos los caracteres son alfabéticos
cadena_alfabetica = "Hola"
es_alfabetico = cadena_alfabetica.isalpha()
print(f"isalpha() en '{cadena_alfabetica}': {es_alfabetico}")

# Verifica si todos los caracteres son alfanuméricos
es_alfanumerico = cadena_alfabetica.isalnum()
print(f"isalnum() en '{cadena_alfabetica}': {es_alfanumerico}")

print("\n=== CONTEO Y LONGITUD ===")

# Cuenta coincidencias de una subcadena
contar_coincidencias = cadena1.count("o")
print(f"count('o') en '{cadena1}': {contar_coincidencias}")

# Cuenta el número total de caracteres
contar_caracteres = len(cadena1)
print(f"len() en '{cadena1}': {contar_caracteres} caracteres")

print("\n=== VERIFICACIÓN DE INICIO/FIN ===")

# Verifica si la cadena empieza con cierta subcadena
empieza_con = cadena1.startswith("Hola")
print(f"startswith('Hola') en '{cadena1}': {empieza_con}")

# Verifica si la cadena termina con cierta subcadena
termina_con = cadena1.endswith("Juan")
print(f"endswith('Juan') en '{cadena1}': {termina_con}")

print("\n=== MODIFICACIÓN DE CADENAS ===")

# Reemplaza una subcadena por otra
cadena_reemplazada = cadena1.replace("Juan", "María")
print(f"replace('Juan', 'María'): '{cadena1}' -> '{cadena_reemplazada}'")

# Elimina espacios en blanco al principio y final
cadena_con_espacios = "   Hola Mundo   "
cadena_limpia = cadena_con_espacios.strip()
print(f"strip(): '{cadena_con_espacios}' -> '{cadena_limpia}'")

print("\n=== DIVISIÓN DE CADENAS ===")

# Divide la cadena usando espacios como separador
cadena_separada = cadena1.split()
print(f"split() en '{cadena1}': {cadena_separada}")

# Divide la cadena usando una coma como separador
cadena_con_comas = "manzana,pera,naranja"
cadena_separada_por_comas = cadena_con_comas.split(",")
print(f"split(',') en '{cadena_con_comas}': {cadena_separada_por_comas}")

# Une una lista de cadenas en una sola cadena
lista_palabras = ['Hola', 'mundo', 'Python']
cadena_unida = " ".join(lista_palabras)
print(f"join(): {lista_palabras} -> '{cadena_unida}'")

# Acceso a elementos individuales después de dividir
if cadena_separada:
    print(f"Primer elemento después de split(): '{cadena_separada[0]}'")
    