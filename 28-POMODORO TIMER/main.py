from tkinter import *
import math

import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
# ---------------------------- CONSTANTS ------------------------------- #
FONT_NAME = "Courier"
WORK_MIN = 60
WORK_SEC=WORK_MIN*60
SHORT_BREAK_MIN = 10
SHORT_BREAK_SEC = SHORT_BREAK_MIN *60
LONG_BREAK_MIN = 20
LONG_BREAK_SEC =LONG_BREAK_MIN*60
REPS=0
timer_var=None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global REPS
    window.after_cancel(timer_var)
    canvas.itemconfig(record, text="")
    canvas.itemconfig(timer, text="Timer",fill="deeppink")
    canvas.itemconfig(clock, text="00:00")
    REPS=0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global REPS
    REPS+=1
    if REPS%8==0:
        count_down(LONG_BREAK_SEC)
        canvas.itemconfig(timer, fill="red",text="LONG BREAK")
    elif REPS%2==0:
        count_down(SHORT_BREAK_SEC)
        canvas.itemconfig(timer, text="SHORT BREAK",fill="pink")
    else:
        count_down(WORK_SEC)
        canvas.itemconfig(timer,text="WORK",fill="green")


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global timer_var
    count_min=math.floor(count/60)
    count_sec=count % 60
    if count_sec<10:
        count_sec=f"0{count_sec}"
    if count_min<10:
        count_min=f"0{count_min}"
    canvas.itemconfig(clock, text=f"{count_min}:{count_sec}")


    if count > 0:
        timer_var=window.after(1000,count_down,count-1)
    else:
        start_timer()
        mark=""
        for i in range(math.floor(REPS/2)):
            mark+="✔️"
        canvas.itemconfig(record,text=mark)

# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("POMODORO")


canvas=Canvas(width=724,height=720)
image_path = resource_path("strawberry.png")
photo_image = PhotoImage(file=image_path)
#photo_image=PhotoImage(file="strawberry.png")
canvas.create_image(362,360,image=photo_image)
canvas.grid(row=3,column=3)

clock=canvas.create_text(362,330,text="00:00",fill="purple",font=(FONT_NAME,80,"bold"))
timer=canvas.create_text(362,60,text="Timer",font=(FONT_NAME,80,"italic"),fill="deeppink")
record=canvas.create_text(385,600,font=(FONT_NAME,20,"italic"),fill="green")

start_button=Button(text="START",height=2,width=10,command=start_timer)
canvas.create_window(100,600,window=start_button)

reset_button=Button(text="RESET",height=2,width=10,command=reset_timer)
canvas.create_window(620,600,window=reset_button)


window.mainloop()