from turtle import Screen, Turtle

timmy_turtle = Turtle()
timmy_turtle.shape("turtle")
# timmy_turtle.fillcolor("red")

colors = ["violet", "indigo", "blue", "green", "yellow", "orange", "red"]
timmy_turtle.fillcolor("red")

for n in range(3,10):
    timmy_turtle.pencolor(colors[n-3])
    for _ in range(n):
        timmy_turtle.forward(100)
        timmy_turtle.right(360/n)


screen = Screen()
screen.exitonclick()
