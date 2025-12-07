# Creando una funcion que muestre la serie fibonacci entre 0 el numero dado

# Primer Código: Función Fibonacci:
def fibonacci(num):
    a,b = 0,1  # Inicializa los dos primeros números de Fibonacci
    fibonacci_lista = [0]  # Lista para almacenar la serie, empieza con 0
    
    for i in range(num):
        if b > num:  # Si el siguiente número excede el límite
            return fibonacci_lista  # Retorna la lista actual
        else: 
            fibonacci_lista.append(b)  # Agrega el número a la lista
            a,b = b,a+b  # Actualiza valores: a toma el valor de b, b toma la suma
            
resultado = fibonacci(34)
print(resultado)  # Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


# Versión mejorada:
def fibonacci_mejorado(num):
    if num < 0: return []
    
    a, b = 0, 1
    fibonacci_lista = [0]
    
    while b <= num:
        fibonacci_lista.append(b)
        a, b = b, a + b
    
    return fibonacci_lista


# Segundo Código: Números Primos con Lambda:
primos_hasta = lambda num: list(filter(lambda x: all(x % i !=0 for i in range(2, int(x ** 0.5) + 1)), range(2, num)))
print(primos_hasta(15))  # Output: [2, 3, 5, 7, 11, 13]


#Versión más legible:
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def primos_hasta_legible(num):
    return [x for x in range(2, num) if es_primo(x)]
