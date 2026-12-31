from tkinter import *
#WINDOWS
window=Tk()
window.title("MILES TO KILOMETER CONVERTER")
window.minsize(width=300, height=100)

#LABEL
is_equal_to=Label(text="is equal to", font=("Arial",15))
is_equal_to.grid(column=0, row=2)

MILES=Label(text="MILES",font=("Arial",15))
MILES.grid(column=3, row=1)

KM=Label(text="KM",font=("Arial",15))
KM.grid(column=3, row=3)

ANS=Label(text="0",font=("Arial",20))
ANS.grid(column=1, row=2)

#BUTTONS
def click():
    global KM
    entry=miles.get()
    miles_to_calc=float(entry)
    km=miles_to_calc * 1.60934
    ANS.config(text=str(km))
button=Button(text="Calculate",command=click)
button.grid(column=1, row=4)

#ENTRY
miles=Entry()
miles.grid(column=1, row=1)

window.mainloop()
