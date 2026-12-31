from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def pw_generate():
    nr_letters = random.randint(0,10)
    nr_symbols = random.randint(2,4)
    nr_numbers = random.randint(2,4)

    password_letters=[random.choice(letters) for i in range(nr_letters)]
    password_symbols=[random.choice(symbols) for j in range(nr_symbols)]
    password_numbers=[random.choice(numbers) for k in range(nr_numbers)]

    password_list=password_letters + password_symbols + password_numbers
    random.shuffle(password_list)
    pw="".join(password_list)
    pyperclip.copy(pw)

    e_pw.insert(0,pw)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website=e_web.get().upper()
    password=e_pw.get()
    username=e_un.get()
    new_data={
        website:{
            "username":username,
            "password":password
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showerror("Error","Please enter a valid input")
    else:
        is_ok=messagebox.askokcancel(title=e_web.get(),message=f"These are the details entered: \nEmail/Username: {e_un.get()} \nPassword: {e_pw.get()}")
        if is_ok:
            try:
                with open("data.json","r") as file:
                    data=json.load(file)
            except FileNotFoundError:
                with open("data.json","w") as file:
                    json.dump(new_data,file,indent=4)
            else:
                data.update(new_data)

                with open ("data.json","w") as file:
                    json.dump(data,file,indent=4)
            finally:
                e_web.delete(0,END)
                e_pw.delete(0,END)


#-------------------------SEARCH FUNCTION------------------------------#
def search():
    website=e_web.get().upper()

    try:
        with open ("data.json") as file:
            data=json.load(file)
            if website in data:
                username = data[website]["username"]
                password = data[website]["password"]
                messagebox.showinfo(title=website, message=f"Username: {username} \nPassword: {password}")

            else:
                messagebox.showinfo("Error", f"No details for {website} exists")
    except FileNotFoundError:
        messagebox.showinfo("Error","No data file found")


# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("Password Manager")
window.config(padx=50,pady=50,bg="pink")

photo=PhotoImage(file="logo.png")
canvas=Canvas(width=200,height=200,bg="pink",highlightthickness=0)
canvas.create_image(120,100,image=photo)
canvas.grid(row=0,column=1)

l_web=Label(window,text="Website:",bg="pink",height=1)
l_web.grid(row=1,column=0)
l_un=Label(window,text="Email/Username:",bg="pink",height=1)
l_un.grid(row=2,column=0)
l_pw=Label(window,text="Password:",bg="pink",height=1)
l_pw.grid(row=3,column=0)

b_genpw=Button(text="Generate Password",height=1,width=17,highlightthickness=0,bg="pink",command=pw_generate)
b_genpw.grid(row=3,column=2,sticky=W,padx=0)
b_add=Button(text="Add",height=1,width=45,highlightthickness=0,bg="pink",command=save)
b_add.grid(row=4,column=1,columnspan=2)
b_search=Button(text="Search",height=1,width=17,bg="pink",command=search)
b_search.grid(row=1, column=2,sticky=W,padx=0)

e_web=Entry(window,width=28)
e_web.grid(row=1,column=1,sticky=E,padx=0)
e_web.focus()
e_un=Entry(window,width=46)
e_un.grid(row=2,column=1,columnspan=2,padx=5,pady=5)
e_un.insert(0,"youremail")
e_pw=Entry(window,width=28)
e_pw.grid(row=3,column=1,sticky=E,padx=0)





window.mainloop()