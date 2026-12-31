#import colorgram
#colors = colorgram.extract('spot-painting.jpg', 20)
#spot=[]
#for color in colors:
#   r=color.rgb.r
#   g=color.rgb.g
#   b=color.rgb.b
#   new_color=(r,g,b)
#   spot.append(new_color)

from turtle import Turtle,Screen
import random


timmy = Turtle()
screen = Screen()
timmy.hideturtle()
timmy.penup()
screen.colormode(255)

color_list=[(242, 60, 32), (133, 35, 63), (94, 109, 189), (43, 134, 65), (156, 60, 97), (234, 163, 13), (237, 227, 232), (228, 105, 158), (238, 120, 42), (228, 42, 63), (40, 113, 196), (35, 49, 111), (70, 42, 68), (24, 88, 54), (151, 215, 227), (135, 158, 193), (67, 159, 65)]

def draw_dot():
    for j in range(10):
        timmy.color(random.choice(color_list))
        timmy.dot(20)
        timmy.forward(50)



timmy.setposition(-250,-250)
for i in range(5):
    draw_dot()
    for r in range(2):
        timmy.left(90)
        timmy.forward(50)
    draw_dot()
    for l in range(2):
        timmy.right(90)
        timmy.forward(50)



screen.exitonclick()