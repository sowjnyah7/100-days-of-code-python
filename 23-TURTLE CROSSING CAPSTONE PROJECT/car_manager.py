COLORS = ["red", "orange", "yellow", "green", "blue", "purple","deeppink"]
MOVE_INCREMENT = 10
cars=[]
from turtle import Turtle
import random


class CarManager:
    def __init__(self):
        new_car=self.turtle = Turtle("square")
        new_car.hideturtle()
        new_car.color(random.choice(COLORS))
        new_car.penup()
        new_car.shapesize(1, 2)
        new_car.setposition(280, random.randint(-250, 250))
        new_car.setheading(180)
        new_car.showturtle()
        self.cars=cars
        cars.append(new_car)

    def car_move(self):
        for i in cars:
            i.forward(MOVE_INCREMENT)



