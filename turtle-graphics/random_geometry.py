import random
import turtle as t

timmy = t.Turtle()
t.colormode(255)

timmy.pensize(25)
directions = [0, 90, 180, 270]
timmy.speed("fastest")


def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)


for _ in range(200):
    timmy.pencolor(random_color())
    timmy.setheading(random.choice(directions))
    timmy.forward(20)


screen = t.Screen()
screen.exitonclick()
