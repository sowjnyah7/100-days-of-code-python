#--------------------IMPORTING REQUIRED MODULES--------------------#
from tkinter import *
import pandas
import random
#-----------------------------CONSTANTS-----------------------------#
BACKGROUND_COLOR = "#B1DDC6"
try:
    file=pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    og_file=pandas.read_csv("data/french_words.csv")
    data_dict = og_file.to_dict(orient="records")
else:
    data_dict=file.to_dict(orient="records")
current_card= {}

#----------------------------WORKING----------------------------#
def next_card():
    global current_card,timer
    window.after_cancel(timer)
    current_card=random.choice(data_dict)
    canvas.itemconfig(word_label,text=current_card["French"],fill="coral")
    canvas.itemconfig(title_label,text="Française",fill="coral")
    canvas.itemconfig(card,image=card_front)
    timer=window.after(3000,func=flip_card)

def flip_card():
    canvas.itemconfig(title_label,text="English",fill="blue")
    canvas.itemconfig(word_label,text=current_card["English"],fill="blue")
    canvas.itemconfig(card,image=card_back)

def is_known():
    data_dict.remove(current_card)
    to_learn=pandas.DataFrame(data_dict)
    to_learn.to_csv("data/words_to_learn.csv",index=False)

    next_card()



#-------------------------SETTING UP THE UI-------------------------#
window = Tk()
window.title("FLASH CARDS")
window.config(background=BACKGROUND_COLOR,highlightthickness=0,padx=50,pady=50)

timer=window.after(3000,func=flip_card)

card_front=PhotoImage(file="./images/card_front.png")
card_back=PhotoImage(file="./images/card_back.png")
right_img=PhotoImage(file="./images/right.png")
wrong_img=PhotoImage(file="./images/wrong.png")

canvas = Canvas(width=800,height=526,bg=BACKGROUND_COLOR , highlightthickness=0)
card=canvas.create_image(400,263,image=card_front)
canvas.grid(row=0, column=0, columnspan=2,rowspan=2)

title_label=canvas.create_text(400,150,font=("Ariel",40,"italic"),fill="coral")
word_label=canvas.create_text(400,263,font=("Ariel",60,"bold"),fill="coral")


right=Button(image=right_img,bg=BACKGROUND_COLOR,highlightthickness=0,command=is_known)
right.grid(row=2, column=1)
wrong=Button(image=wrong_img,bg=BACKGROUND_COLOR,highlightthickness=0,command=next_card)
wrong.grid(row=2, column=0)

next_card()



window.mainloop()



