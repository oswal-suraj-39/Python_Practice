# Write Python GUI program to create a digital clock with Tkinter to display the time.


from tkinter import *

top = Tk()
    
def timeUpdate():
    from time import strftime
    current_time = strftime('%H:%M:%S %p')
    label.config(text=current_time)
    label.after(1000, timeUpdate)    
    
label = Label(top, font=('calibri', 40, 'bold'), background='black', foreground='white')
label.pack(anchor='center')

timeUpdate()

top.mainloop()