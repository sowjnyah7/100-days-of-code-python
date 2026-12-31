from turtle import Turtle, Screen
timmy=Turtle()
screen=Screen()

screen.listen(xdummy=None, ydummy=None)

def forwards():
    timmy.forward(100)

def backwards():
    timmy.backward(100)

def left():
    timmy.left(90)

def right():
    timmy.right(90)

def clear():
    timmy.reset()

def clockwise():
    timmy.right(1)
    timmy.forward(1)

def counter_clockwise():
    timmy.left(1)
    timmy.forward(1)



screen.onkey(forwards,"w")
screen.onkey(backwards, "s")
screen.onkey(left, "4")
screen.onkey(right, "6")
screen.onkey(clear,"c")
screen.onkey(clockwise,"d")
screen.onkey(counter_clockwise,"a")












screen.exitonclick()