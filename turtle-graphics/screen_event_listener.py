from turtle import Screen, Turtle

timmy = Turtle()
screen = Screen()


def move_forwards():
    timmy.forward(100 )

def move_backwards():
    timmy.backward(100)

def turn_left():
    timmy.left(90)

def turn_right():
    timmy.right(90)

def clear_screen():
    timmy.home()
    timmy.clear()


screen.listen()
screen.onkey(key="w",fun=move_forwards)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a",fun=turn_left)
screen.onkey(key="d", fun= turn_right)
screen.onkey(key="c", fun= clear_screen)
screen.exitonclick()