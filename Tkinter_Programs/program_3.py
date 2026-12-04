# Write Python GUI program to create background with changing colors

from tkinter import *

top = Tk()
top.geometry("400x400")

def change_color():
    if (top.cget("bg") == "blue"):
        top.configure(bg="red")
    elif (top.cget("bg") == "red"):
        top.configure(bg="green")
    elif (top.cget("bg") == "green"):
        top.configure(bg="blue")
    elif (top.cget("bg") == "SystemButtonFace"):
        top.configure(bg="red")

button = Button(top, text="Change Color", command=change_color)
button.pack(anchor='center')

top.mainloop()