# Área de un cuadrado (lado * lado) 
area_cuadrado = lambda a: a ** 2

# Área de un rectángulo (base * altura)
area_rectangulo = lambda b, h: b * h

# Área de un triángulo (base * altura * 1/2)
area_triangulo = lambda b, h: (b * h) * 1/2

# Área de un círculo (π * radio^2)
import math
area_circulo = lambda r: math.pi * r ** 2

# Área de un trapecio ((base_mayor + base_menor) * altura * 1/2)
area_trapecio = lambda B, b, h: ((B + b) * h) * 1/2

# Área de un rombo ((diagonal_mayor * diagonal_menor) * 1/2)
area_rombo = lambda D, d: (D * d) * 1/2

# Área de un hexágono regular ((3 * sqrt(3) / 2) * lado^2)
area_hexagono = lambda a: (3 * math.sqrt(3) / 2) * a ** 2
