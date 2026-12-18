import time
from turtle import Screen

screen = Screen()
screen.screensize(canvheight=600, canvwidth=600,bg="black")
screen.title("Snake Game!")
screen.tracer(0)


starting_positions = [(0,0),(-20,0),(-40,0)]
segments = []
is_game_on = True
colors = ["green","red","blue"]




def move_snake(segments):
    for seg in range(len(segments)-1,0, -1):
        new_x = segments[seg-1].xcor()
        new_y = segments[seg-1].ycor()
        segments[seg].goto(new_x,new_y)

    segments[0].forward(20)



while is_game_on:
    screen.update()
    time.sleep(0.1)
    move_snake(segments)


screen.exitonclick()
