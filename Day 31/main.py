from  tkinter import *
import pandas
import random
change_word = {}
GREEN = "#9bdeac"
to_learn = {}
try:
    data = pandas.read_csv("./data/need_to_learn.csv")
except FileNotFoundError:
    original_file = pandas.read_csv("./data/french_words.csv")
    to_learn = original_file.to_dict(orient="records")

else:

    to_learn = data.to_dict(orient="records")



def change_word_fun(choice):
    global change_word ,timer
    window.after_cancel(timer)
    change_word = random.choice(to_learn)
    canvas.itemconfigure(french_txt, text="French",fill= "black")
    canvas.itemconfigure(f_word, text=f"{change_word["French"]}",fill = "black")
    canvas.itemconfigure(image,image=card_front_img)
    timer = window.after(3000, func=card_change)
    if choice == "need":
        to_learn.remove(change_word)
        new = pandas.DataFrame(to_learn)
        new.to_csv("./data/need_to_learn.csv",index=False)


def card_change():

    canvas.itemconfigure(image, image=card_back_img)
    canvas.itemconfigure(french_txt, text="English",fill="White")
    canvas.itemconfigure(f_word, text=f"{change_word["English"]}",fill = "white")



window = Tk()
window.title("Capstone Project")
window.config(bg=GREEN,pady=20,padx=20,highlightthickness=0)
timer = window.after(3000, func=card_change)

canvas = Canvas(width=500,height=328,highlightthickness=0,bg=GREEN)

card_front_img = PhotoImage(file="images/card_front_500x328.png")
card_back_img = PhotoImage(file="images/card_back_500x328.png")
image = canvas.create_image(250,175,image=card_front_img)
canvas.grid(row=0, column=0, columnspan=2)
french_txt = canvas.create_text(250,100,text="Title",font=("Arial",30,"italic"))
f_word = canvas.create_text(250,175,text="word",font=("Arial",40,"bold"))

right_img =PhotoImage(file="./images/right.png")
right_button = Button(image=right_img,command=lambda :change_word_fun("need"),highlightthickness=0,border=0)
right_button.grid(row=1,column=1,pady=10)

wrong_img = PhotoImage(file="./images/wrong.png")
wrong_button = Button(image=wrong_img,command=lambda :change_word_fun("no need"),highlightthickness=0,border=0)
wrong_button.grid(row=1,column=0,pady=10)


change_word_fun("")


window.mainloop()