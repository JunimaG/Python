# Generar 1000 mails con su nombre
name = input("Ingresar nombre: ")
cant = 1000

for i in range(cant):
    mail = f'{name}{i}@mail.com'
    print(mail)
    