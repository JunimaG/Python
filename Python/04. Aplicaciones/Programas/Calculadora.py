import time, math
from math import sqrt

# Repeat variable
while (True):
    
    # Separation
    print("------------------------------")
    print("Welcome, how can I help you?")
    print("------------------------------")
    # Main menu
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Root")
    print("7. quadratic function")
    print("------------------------------")

    # we ask you to select an operation
    option = input("Select option (1/2/3/4/5/6/7): ")
    print("------------------------------")
    
    # Mathematical operations
    def addition(a, b):
        return a + b
    def subtraction(a, b):
        return a - b
    def multiplication(a, b):
        return a * b
    def division(a, b):
        return a / b
    def power(a, b):
        return a ** b 
    def root(a, r):
        return a ** r
    def quadraticFunction(a, b, c):
        d = b ** 2 - (4 * a * c)
        if(d == 0):
            x1 = -b / (2 * a)
            return str(x1)
        elif(d > 0):
            x1 = (-b + sqrt(d)) / (2 * a)
            x2 = (-b - sqrt(d)) / (2 * a)
            return str(x1) + " , " + str(x2)
        else:
            x1 = -b / (2 * a)
            rComplex = math.sqrt((-d / (2 * a)))
            return str(x1) + " + " + str(rComplex) + " i " + str(x1) + " - " + str(rComplex) + " i "


    print("------------------------------")
    # We ask you to enter the numbers to operate
    if option in ["1", "2", "3", "4", "5"]:
        a = float(input("first number: "))
        b = float(input("Second number: "))
    elif option in ["6"]:
         a = float(input("first number: "))
         r = float(1/2)
    elif option in ["7"]:
        a = float(input("a: "))
        b = float(input("b: "))
        c = float(input("c: "))        
    
    print("------------------------------")

    # Results of mathematical operations
    if option == '1':
        print(a, "+", b, "=", addition(a, b))
    elif option == '2':
        print(a, "-", b, "=", subtraction(a, b))
    elif option == '3':
        print(a, "*", b, "=", multiplication(a, b))
    elif option == '4':
        print(a, "/", b, "=", division(a, b))
    elif option == '5':
        print(a, "**", b, "=", power(a, b))
    elif option =='6':
        print(a, "**", r, "=", root(a, r))
    elif option =='7':
        print("x", "=", quadraticFunction(a, b, c))
        
    else:
        print("Option invalid")
        
    print("------------------------------")


