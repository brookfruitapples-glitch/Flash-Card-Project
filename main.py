from tkinter import *
import pandas
import random
BACKGROUND_COLOR = "#B1DDC6"
try:
    data = pandas.read_csv("Project/flash-card-project-start/data/Words_to_Learn.csv")
except FileNotFoundError:
    data = pandas.read_csv("Project/flash-card-project-start/data/french_words.csv")
data_dict = data.to_dict(orient="records")
current_card = {}

def Change_card():
    global current_card
    global flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(data_dict)
    #print(random_word["French"])
    Canva.itemconfig(title_text,text="French",fill="Black")
    Canva.itemconfig(word_text,text=current_card["French"],fill="Black")
    Canva.itemconfig(canva_image, image=my_image)
    window.after(3000, func=flip)

def flip():
    Canva.itemconfig(title_text, text="English",fill="White")
    Canva.itemconfig(word_text, text=current_card["English"],fill="White")
    Canva.itemconfig(canva_image, image=new_image)

def is_known():
    data_dict.remove(current_card)
    # print(len(data_dict))
    data = pandas.DataFrame(data_dict)
    data.to_csv("Project/flash-card-project-start/data/Words_to_Learn.csv",index=False)
    Change_card()
window = Tk()
window.title("Flashy")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

flip_timer = window.after(3000,func=flip)

Canva = Canvas(width=800,height=526)
my_image = PhotoImage(file="Project/flash-card-project-start/images/card_front.png")
canva_image=Canva.create_image(400,263, image=my_image)
Canva.config(bg=BACKGROUND_COLOR,highlightthickness=0)
new_image = PhotoImage(file="Project/flash-card-project-start/images/card_back.png")

Canva.grid(row=0,column=0,columnspan=3)

button_wrong = PhotoImage(file="Project/flash-card-project-start/images/wrong.png")
button1 = Button(image=button_wrong, highlightthickness=0,command=Change_card)

button1.grid(row=1,column=0)

button_right = PhotoImage(file="Project/flash-card-project-start/images/right.png")
button2 = Button(image=button_right, highlightthickness=0,command=is_known)

button2.grid(row=1,column=2)

title_text = Canva.create_text(400,150,text="",font=("Ariel",40,"italic"))

word_text = Canva.create_text(400,263,text="",font=("Ariel",60,"bold"))


Change_card()

window.mainloop()