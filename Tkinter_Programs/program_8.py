# Write Python GUI program to add menu bar with name of colors as options 
# to change the background color as per selection from menu option.

from tkinter import *

top = Tk()
top.geometry("400x300")

def change_color(color):
    top.configure(bg=color)

menuBar = Menu(top)

DropDownMenu = Menu(menuBar, tearoff=0)

menuBar.add_cascade(label="Colors", menu=DropDownMenu)

DropDownMenu.add_command(label="Default", command=lambda: change_color("white"))
DropDownMenu.add_command(label="Red", command=lambda: change_color("red"))
DropDownMenu.add_command(label="Green", command=lambda: change_color("green"))
DropDownMenu.add_command(label="Blue", command=lambda: change_color("blue"))

top.config(menu=menuBar)

top.mainloop()