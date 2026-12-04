# Write Python GUI program to create background with changing colors

from tkinter import *

top = Tk()
top.geometry("400x400")

button = Button(top, text="Change Color")
button.pack(anchor='center')

top.mainloop()