def es_primo(num):
    
    # Verifica si un número es primo.
    # num (int): Número a verificar
    # bool: True si es primo, False si no lo es
   
    # Casos especiales
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    
    # Solo verificamos divisores impares hasta la raíz cuadrada
    # Esto optimiza significativamente el rendimiento
    for i in range(3, int(num**0.5) + 1, 2):
        if num % i == 0:
            return False
    
    return True


def primos_hasta(num):
    # Retorna una lista con todos los números primos hasta el número dado.
   
    if num < 2:
        return []
    
    # Incluimos el 2 manualmente y luego solo verificamos números impares
    primos = [2]
    
    # Solo iteramos sobre números impares (comenzando desde 3)
    for i in range(3, num + 1, 2):
        if es_primo(i):
            primos.append(i)
    
    return primos


# Ejemplo de uso
if __name__ == "__main__":
    limite = 98
    resultado = primos_hasta(limite)
    print(f"Números primos hasta {limite}:")
    print(resultado)
    print(f"\nTotal: {len(resultado)} números primos")
    