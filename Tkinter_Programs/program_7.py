# Write Python GUI program to display an alert message when a button is pressed.

from tkinter import *
from tkinter import messagebox

top = Tk()
top.geometry("400x300")

button = Button(top, text="Click Me")
button.pack(pady=20)

top.mainloop()