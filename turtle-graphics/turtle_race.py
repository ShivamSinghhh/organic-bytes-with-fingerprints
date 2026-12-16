import random
import time
from turtle import Screen, Turtle

screen = Screen()

screen.setup(width=500, height=400)
colors = list(reversed(["violet", "indigo", "blue", "green", "yellow", "orange", "red"]))
y_positions = [-180, -120, -60, 0, 60, 120, 180]

is_race_on = False
user_bet = screen.textinput(
    title="Make your bet!",
    prompt=f"Which turtle will win the race? Enter a colour : {colors}",
)
turtle_participants: list[Turtle] = []

for turtle_index in range(len(colors)):
    timmy = Turtle(shape="turtle")
    timmy.color(colors[turtle_index])
    timmy.penup()
    timmy.goto(-230, y_positions[turtle_index])
    turtle_participants.append(timmy)


def start_race():
    pass


if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in turtle_participants:
        if turtle.xcor() > 230:
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"Whoa! you won the bet! The winning color is :{winning_color}")
            else:
                print(f"Ahh! you lost the bet! The winning color is : {winning_color}")
            is_race_on = False
        rand_distance = random.randint(0, 10)
        turtle.pendown()
        turtle.forward(rand_distance)
        sleep_timing = random.uniform(0, 0.2)
        print(f"sleep timing is : {sleep_timing}")
        time.sleep(sleep_timing)


screen.exitonclick()
