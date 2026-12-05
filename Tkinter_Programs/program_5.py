# Write python GUI program to generate a random password 
# with upper and lower case letters.

from tkinter import *
import random as r

top = Tk()

def generate_password():
    looped = 1
    password = ""
    password_length = int(entry.get())
    
    while looped <= password_length:
        number = r.randrange(33, 126)
        character = chr(number)
        password += character
        looped += 1
    
    label2.config(text=password)
   
label1 = Label(top, text="Enter your new password length: ")
label1.pack(anchor=W)

entry = Entry(top)
entry.pack(anchor=W)    
    
button = Button(top, text="Generate Password", command=generate_password)
button.pack(anchor=W)

label2 = Label(top, text="Click the button to generate a password")
label2.pack(anchor=W)

top.mainloop()