# Write a Python GUI program to create a label 
# and change the label font style (font name, bold, size). 
# Specify separate check button for each style.

from tkinter import *

top = Tk()

font_family = "Arial"
font_size = 12
is_bold = False

def font_name():
    global font_family
    font_family = "Times New Roman"
    label.config(font=(font_family, font_size, "bold" if is_bold else "normal"))

def font_bold():
    global is_bold
    is_bold = not is_bold
    label.config(font=(font_family, font_size, "bold" if is_bold else "normal"))

def font_size_increase():
    global font_size
    font_size += 2
    label.config(font=(font_family, font_size, "bold" if is_bold else "normal"))

def font_size_decrease():
    global font_size
    if font_size > 2:
        font_size -= 2
        label.config(font=(font_family, font_size, "bold" if is_bold else "normal"))

button1 = Button(top, text="Font Name", command=font_name)
button1.grid(row=0, column=0)

button2 = Button(top, text="Bold", command=font_bold)
button2.grid(row=0, column=1)

button3 = Button(top, text="Size Increase", command=font_size_increase)
button3.grid(row=0, column=2)

button4 = Button(top, text="Size Decrease", command=font_size_decrease)
button4.grid(row=0, column=3)

label = Label(top, text="Hello world", font=(font_family, font_size))
label.grid(row=1, column=0, columnspan=4)

top.mainloop()