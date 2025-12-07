
import math

# Área de un polígono regular (n lados): (n * lado^2) / (4 * tan(π/n))
area_poligono_regular = lambda n, a: (n * a ** 2) / (4 * math.tan(math.pi / n))

# Área de un sector circular: (π * r^2 * ángulo) / 360
area_sector = lambda r, x: (math.pi * r ** 2 * x) / 360

# Área de una elipse: π * a * b
area_elipse = lambda a, b: math.pi * a * b

# Área superficial de una esfera: 4 * π * r^2
area_superficie_esfera = lambda r: 4 * math.pi * r ** 2

# Área lateral de un cilindro: 2 * π * r * h
area_lateral_cilindro = lambda r, h: 2 * math.pi * r * h

# Área total de un cilindro: 2 * π * r * (h + r)
area_total_cilindro = lambda r, h: 2 * math.pi * r * (h + r)
