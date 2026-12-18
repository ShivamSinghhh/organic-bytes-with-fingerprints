from turtle import Turtle

STARTING_POSITIONS = [(0,0), (-20,0), (-40,0)]

class Snake:

    def __init__(self):
        self.segments = []

    def create_snake_body(self):
        for i, position in enumerate(STARTING_POSITIONS):
            new_segment = Turtle("square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(position)
            self.segments.append(new_segment)

    def move_snake(self):
        for seg in range(len(self.segments)-1,0,-1):
            x_new = self.segments[seg-1].xcor()
            y_new = self.segments[seg-1].ycor()
            self.segments[seg].goto(x_new,y_new)
        self.segments[0].forward(20)

