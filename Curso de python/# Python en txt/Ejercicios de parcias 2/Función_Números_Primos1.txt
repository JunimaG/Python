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


def primos_hasta_criba(num):
   
    # Implementación de la Criba de Eratóstenes para encontrar primos.
    # Más eficiente para rangos grandes.
    
    if num < 2:
        return []
    
    # Inicializamos un array booleano
    es_primo = [True] * (num + 1)
    es_primo[0] = es_primo[1] = False
    
    for i in range(2, int(num**0.5) + 1):
        if es_primo[i]:
            # Marcamos todos los múltiplos como no primos
            for j in range(i*i, num + 1, i):
                es_primo[j] = False
    
    # Recopilamos los números que siguen siendo True
    return [i for i in range(2, num + 1) if es_primo[i]]


# Ejemplo de uso y comparación
if __name__ == "__main__":
    limite = 98
    
    print("Método original mejorado:")
    resultado1 = primos_hasta(limite)
    print(resultado1)
    
    print("\nCriba de Eratóstenes:")
    resultado2 = primos_hasta_criba(limite)
    print(resultado2)
    
    print(f"\nTotal de primos hasta {limite}: {len(resultado1)}")
    print(f"Ambos métodos dan el mismo resultado: {resultado1 == resultado2}")
    