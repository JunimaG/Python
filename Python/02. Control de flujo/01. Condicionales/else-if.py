# Se definen las variables de ingreso y gasto mensual
ingreso_mensual = 72000
gastos_mensuales = 80000

# Se evalúan condiciones usando estructuras if anidadas y elif (else if)

# Primer bloque: si el ingreso mensual es mayor a 10,000
if ingreso_mensual > 10000:
    # Se verifica si los gastos superan los ingresos → déficit
    if ingreso_mensual - gastos_mensuales < 0:
        print("Estas en deficit.")
    # Se verifica si el sobrante mensual es mayor a 3,000 → buena situación financiera
    elif ingreso_mensual - gastos_mensuales > 3000:
        print("Estas bien.")
    # Si el sobrante es positivo pero menor o igual a 3,000 → advertencia sobre gastos
    else:
        print("Estas gastando mucho, hay que ver si te alcanza.")

# Segundo bloque: si el ingreso está entre 1,001 y 10,000
elif ingreso_mensual > 1000:
    print("Estas bien.")

# Tercer bloque: si el ingreso está entre 501 y 1,000
elif ingreso_mensual > 500:
    print("Estas bien, pero podría mejorar.")

# Cuarto bloque: si el ingreso está entre 201 y 500
elif ingreso_mensual > 200:
    print("Estas bien, pero se puede mejorar mucho más.")

# Último caso: si el ingreso es menor o igual a 200
else:
    print("No te alcanza el dinero.")
    