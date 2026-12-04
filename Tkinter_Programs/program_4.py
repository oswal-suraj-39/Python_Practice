# 

from tkinter import *

top = Tk()

button1 = Button(top, text="Font Name")
button1.grid(row=0, column=0)

button2 = Button(top, text="Bold")
button2.grid(row=0, column=1)

button3 = Button(top, text="Size Increase")
button3.grid(row=0, column=2)

button4 = Button(top, text="Size Decrease")
button4.grid(row=0, column=3)

label = Label(top, text="Hello world")
label.grid(row=1, column=0, columnspan=4)

top.mainloop()