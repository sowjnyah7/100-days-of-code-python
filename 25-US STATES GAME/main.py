import turtle
import pandas

screen=turtle.Screen()
screen.title("U.S.STATES GAME")

image="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

# def get_mouse_click_coor(x,y):
#     print(x,y)
#
# turtle.onscreenclick(get_mouse_click_coor)
# turtle.mainloop()
# screen.exitonclick()

state_list=[]

data=pandas.read_csv("50_states.csv")
all_states=data.state.to_list()


while len(state_list)<len(all_states):
    answer_state=screen.textinput(f"{len(state_list)}/50 states guessed correctly", "What is the name of a state?").title()
    #answer=answer_state.title()


    if answer_state=="Exit":
        missing_states=[state for state in all_states if state not in state_list]
        new_data=pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break
    if answer_state in all_states:

        state_list.append(answer_state)

        t=turtle.Turtle()
        t.penup()
        t.hideturtle()
        state_data=data[data.state==answer_state]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(answer_state)



