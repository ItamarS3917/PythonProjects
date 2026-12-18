from tkinter import *

window = Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=300)

my_label = Label(text="I Am a Label", font=("Arial", 24, "bold"), )
my_label.grid(column=0, row=0)


def button_clicked():
    print(input.get())
    my_label.config(text=input.get())


button = Button(text="Click Me", command=button_clicked)
button.grid(column=1, row=1)

button1 = Button(text="New")
button1.grid(column=2, row=0)
input = Entry(width=10)
input.grid(column=3, row=2)

window.mainloop()
