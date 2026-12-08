# Write Python GUI program to add menu bar with name of colors as options 
# to change the background color as per selection from menu option.

from tkinter import *

top = Tk()
top.geometry("400x300")

menuBar = Menu(top)

DropDownMenu = Menu(menuBar, tearoff=0)

menuBar.add_cascade(label="Colors", menu=DropDownMenu)

top.config(menu=menuBar)

top.mainloop()