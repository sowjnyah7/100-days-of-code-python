STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
from turtle import Turtle

class Player:
    def __init__(self):
        self.turtle = Turtle("turtle")
        self.turtle.penup()
        self.turtle.goto(STARTING_POSITION)
        self.turtle.setheading(90)



    def move(self):
        self.turtle.forward(MOVE_DISTANCE)

    def restart(self):
        self.turtle.goto(STARTING_POSITION)
        self.turtle.setheading(90)