from tkinter import *

top = Tk()
   
label1 = Label(top, text="Enter your new password length: ")
label1.pack(anchor=W)

entry = Entry(top)
entry.pack(anchor=W)    
    
button = Button(top, text="Generate Password", command=generate_password)
button.pack(anchor=W)

top.mainloop()