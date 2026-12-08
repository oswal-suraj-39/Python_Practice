# Write Python GUI program to display an alert message when a button is pressed.

from tkinter import *
from tkinter import messagebox

top = Tk()
top.geometry("400x300")

def show_alert():
    messagebox.showwarning("Alert", "Warning!")

button = Button(top, text="Click Me", command=show_alert)
button.pack(pady=20)

top.mainloop()