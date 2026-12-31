from turtle import Turtle
#-----------------------------------------------------------------------------------------------
#to convert to desktop app
import os
import shutil
import sys


def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)


def get_save_path(filename="data.txt"):
    if getattr(sys, "frozen", False):
        app_dir = os.path.dirname(sys.executable)
    else:
        app_dir = os.path.dirname(os.path.abspath(__file__))

    save_file = os.path.join(app_dir, filename)
    bundled_starter = resource_path(filename)
    if not os.path.exists(save_file) and os.path.exists(bundled_starter):
        shutil.copy2(bundled_starter, save_file)

    return save_file
#-----------------------------------------------------------------------------------------------


ALIGN="center"
FONT=("arial",20,"normal")

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        with open(get_save_path("data.txt"),"r") as f:
            content = f.read()
        self.highscore=int(content)
        self.update_score()


    def update_score(self):
        self.clear()
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.write(f"Score:{self.score} High score:{self.highscore}", align=ALIGN, font=FONT)
        self.hideturtle()

    def increase_score(self):
        self.score+=1
        self.update_score()

    def reset_score(self):
        if self.score>self.highscore:
            self.highscore=self.score
            string_score=str(self.highscore)
            with open(get_save_path("data.txt"),"w") as f:
                f.write(string_score)
        self.score=0
        self.update_score()

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align=ALIGN, font=FONT)
