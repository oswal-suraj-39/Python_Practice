# Write Python GUI program to create a digital clock with Tkinter to display the time.


from tkinter import *

top = Tk()
    
label = Label(top, font=('calibri', 40, 'bold'), background='black', foreground='white')
label.pack(anchor='center')

top.mainloop()