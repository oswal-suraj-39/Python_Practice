# Write a Python GUI program to accept dimensions of a cylinder and 
# display the surface area and volume of cylinder.

from tkinter import *

top = Tk()
top.geometry("400x300")

def calculation():
    radius = float(entry_radius.get())
    height = float(entry_height.get())
    
    surface_area = 2 * 3.14159 * radius * (radius + height)
    volume = 3.14159 * radius ** 2 * height
    
    surface_area_label.config(text=f"Surface Area: {surface_area:.2f}")
    volume_label.config(text=f"Volume: {volume:.2f}")
    
label1 = Label(top, text="Enter the radius of the cylinder: ")
label1.grid(row=0, column=0)
entry_radius = Entry(top)
entry_radius.grid(row=0, column=1)

label2 = Label(top, text="Enter the height of the cylinder: ")
label2.grid(row=1, column=0)
entry_height = Entry(top)
entry_height.grid(row=1, column=1)

button = Button(top, text="Calculate", command=calculation)
button.grid(row=2, column=0, columnspan=2)

label3 = Label(top, text="-----Result-----")
label3.grid(row=3, column=0, columnspan=2)

surface_area_label = Label(top, text="Surface Area: ")
surface_area_label.grid(row=4, column=0)

volume_label = Label(top, text="Volume: ")
volume_label.grid(row=5, column=0)

top.mainloop()