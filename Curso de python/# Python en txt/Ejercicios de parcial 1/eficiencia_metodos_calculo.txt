# a) Diferencia en porcentaje entre el método actual y:
     # El método más rápido 
     # El método más lento
     # El promedio de los métodos
     
# Tiempo de convergencia (en iteraciones)
metodo_mas_rapido = 3
metodo_mas_lento = 15
metodo_promedio = 8
newton_raphson = 5

# b) Porcentaje de error que se reduce en:
     # El promedio de los métodos
     # El método actual (Newton-Raphson)
     
# Error inicial vs error final
error_inicial_promedio = 0.1
error_final_promedio = 0.02
error_inicial_newton = 0.15
error_final_newton = 0.005

# c) Aplicar 10 iteraciones de este método a cuantas de otros métodos equivale?¿y al revés?

# Respuestas:

# a) Diferencia en velocidad de convergencia
diferencia_con_rapido = 100 - newton_raphson / metodo_mas_rapido * 100
diferencia_con_lento = 100 - newton_raphson * 1000 // metodo_mas_lento / 10
diferencia_con_promedio = 100 - newton_raphson / metodo_promedio * 100

# Mostrando las diferencias de velocidad
print("Respuesta ejercicio a:")
print("El método Newton-Raphson:")
print(f' - Es un {diferencia_con_rapido:.1f}% más lento que el método más rápido')
print(f' - Es un {diferencia_con_lento:.1f}% más rápido que el método más lento')
print(f' - Es un {diferencia_con_promedio:.1f}% más rápido que el promedio')
print("----------------------")

# b) Calculando el porcentaje de reducción de error
reduccion_error_promedio = 100 - (error_final_promedio / error_inicial_promedio) * 100
reduccion_error_newton = 100 - (error_final_newton / error_inicial_newton) * 100

# Mostrando la eficacia en reducción de error
print("Respuesta ejercicio b:")
print(f' - Un método promedio reduce el error en {reduccion_error_promedio:.1f}%')
print(f' - Newton-Raphson reduce el error en {reduccion_error_newton:.1f}%')
print("----------------------")

# c) Mostrando equivalencias en iteraciones
print("Respuesta ejercicio c:")
print(f' - 10 iteraciones de Newton-Raphson equivalen a {metodo_promedio * 100 // newton_raphson / 10:.1f} iteraciones de métodos promedio')
print(f' - 10 iteraciones de métodos promedio equivalen a {newton_raphson * 100 // metodo_promedio / 10:.1f} iteraciones de Newton-Raphson')
print("----------------------")

# Resultados adicionales
print("Análisis adicional:")
eficiencia_newton = reduccion_error_newton / newton_raphson
eficiencia_promedio = reduccion_error_promedio / metodo_promedio
print(f' - Eficiencia de Newton-Raphson: {eficiencia_newton:.2f}% de reducción por iteración')
print(f' - Eficiencia promedio: {eficiencia_promedio:.2f}% de reducción por iteración')
print(f' - Newton-Raphson es {eficiencia_newton/eficiencia_promedio:.1f} veces más eficiente') 
