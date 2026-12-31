from turtle import Turtle, Screen
import random

is_race_on=False
screen = Screen()

screen.setup(width=500, height=400)
user_bet=screen.textinput(title="Make your bet", prompt="Which colour turtle will win the race?")
print(user_bet)

colours=["purple","blue","green","yellow","orange","red","deeppink"]
my_turtles=[]
yaxis=-150

for i in colours:
    new_turtle=Turtle(shape="turtle")
    new_turtle.color(i)
    new_turtle.penup()
    new_turtle.goto(x=-230,y=yaxis)
    yaxis+=50
    my_turtles.append(new_turtle)

if user_bet:
    is_race_on=True

while is_race_on:
    for turtle in my_turtles:
        if turtle.xcor()>230:
            is_race_on=False
            winning_colour=turtle.pencolor()
            if winning_colour==user_bet:
                print("You win!,The ",winning_colour," turtle is the winner!")
            else:
                print("You lose!, The ",winning_colour," turtle is the winner!")
        random_number=random.randint(0,10)
        turtle.forward(random_number)
