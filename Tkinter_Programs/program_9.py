# Write a Python GUI program to accept dimensions of a cylinder and 
# display the surface area and volume of cylinder.

from tkinter import *

top = Tk()
top.geometry("400x300")
    
label1 = Label(top, text="Enter the radius of the cylinder: ")
label1.grid(row=0, column=0)
entry_radius = Entry(top)
entry_radius.grid(row=0, column=1)

label2 = Label(top, text="Enter the height of the cylinder: ")
label2.grid(row=1, column=0)
entry_height = Entry(top)
entry_height.grid(row=1, column=1)



top.mainloop()