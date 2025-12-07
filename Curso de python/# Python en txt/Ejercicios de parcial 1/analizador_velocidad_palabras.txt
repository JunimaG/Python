# Programa para calcular tiempo de habla
# a) Pedirle al usuario que diga cualquier texto real y:
#    - Calcular cuánto tardaría en decir esa frase
#    - ¿Cuántas palabras dijo?

# b) Si se tarda más de 1 minuto:
#    - Decirle: "Para flaco tampoco te pedí un testamento"

# c) Juan habla un 30% más rápido:
#    - ¿Cuánto tardaría él en decirlo?

# Respuestas:

# Le pedimos al usuario que nos diga una frase (o varias)
frase = input("Decime una frase y te calculo cuánto tardarías si tuvieras que decirla: ")

# Verificamos que la frase no esté vacía
if not frase.strip():
    print("No ingresaste ninguna frase.")
    exit()

# Creamos una lista con todas las palabras de la frase (se separan cada vez que haya un espacio en blanco)
palabras_separadas = frase.split()

# Usamos len() para ver la cantidad de elementos que hay en la lista
cantidad_de_palabras = len(palabras_separadas)

# Velocidad de habla promedio: 2 palabras por segundo
palabras_por_segundo = 2
tiempo_usuario = cantidad_de_palabras / palabras_por_segundo

# Juan habla 30% más rápido
velocidad_juan = palabras_por_segundo * 1.3
tiempo_juan = cantidad_de_palabras / velocidad_juan

# En caso de que tarde más de un minuto en decirlo, le decimos que pare un poco
if tiempo_usuario > 60:
    print("Estas tardando mucho tiempo.")

# Calculamos cuánto tardaría en decir las palabras y se lo decimos
print(f'\nDijiste {cantidad_de_palabras} palabras:')
print(f'Tardarías {tiempo_usuario:.2f} segundos en decirlo')
print(f'Juan lo diría en {tiempo_juan:.2f} segundos')

# Versión alternativa mostrando también en minutos
if tiempo_usuario >= 60:
    minutos_usuario = tiempo_usuario / 60
    minutos_juan = tiempo_juan / 60
    print(f'\nEn minutos:')
    print(f'Usted: {minutos_usuario:.2f} minutos')
    print(f'Juan: {minutos_juan:.2f} minutos')
