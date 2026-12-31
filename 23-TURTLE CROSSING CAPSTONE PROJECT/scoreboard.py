from turtle import Turtle

FONT = ("Courier", 24, "normal")
score=1

class Scoreboard:
    def __init__(self):
        self.score=score
        self.turtle=Turtle()
        self.turtle.hideturtle()
        self.turtle.penup()
        self.turtle.goto(0,260)
        self.turtle.write(f"level:{self.score}",align="center",font=FONT)


    def increase_score(self):
        self.score+=1
        self.turtle.clear()
        self.turtle.write(f"level:{self.score}",align="center",font=FONT)

    def game_over(self):
        self.turtle1=Turtle()
        self.turtle1.hideturtle()
        self.turtle1.write("Game Over",align="center",font=FONT)
