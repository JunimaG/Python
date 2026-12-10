# Crear un programa que dibuje un mandala usando Turtle

import turtle
import random

def mandala(t, tamanio, reps):
    for _ in range(reps):
        t.circle(tamanio)
        t.right(360 / reps)
        t.color(random.random(), random.random(), random.random())

pantalla = turtle.Screen()
pantalla.bgcolor("black")
t = turtle.Turtle()

t.speed(0)
t.width(2)

mandala(t, 100, 100)

pantalla.exitonclick()
