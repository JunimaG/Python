# Crear un programa que muestre una espiral asimétrica que se expanda 
import turtle
cont = 1
t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(0)

while cont < 300:
    t.forward(cont)
    t.color("yellow")
    t.left(143)
    cont += 1
    t.forward(cont)
    t.color("greenyellow")
    t.right(350)
    t.radians()
    t.color("orange")
    t.right(30)
t.hideturtle()
turtle.done()
