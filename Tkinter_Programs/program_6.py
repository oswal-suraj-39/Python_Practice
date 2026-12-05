# Write Python GUI program to accept a number n and 
# check whether it is Prime, Perfect or Armstrong number or not. 
# Specify three radio buttons. 

from tkinter import *

top = Tk()
top.title("Number Checker")
top.geometry("400x250")

def check_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

def check_perfect(n):
    total = 0

    for i in range(1, n):
        if n % i == 0:
            total += i

    return total == n

def check_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = 0

    for digit in digits:
        total += int(digit) ** power

    return total == n

def check_number():
    n = int(entry.get())
    choice = var.get()

    if choice == 1:
        result = "Prime Number" if check_prime(n) else "Not a Prime Number"

    elif choice == 2:
        result = "Perfect Number" if check_perfect(n) else "Not a Perfect Number"

    elif choice == 3:
        result = "Armstrong Number" if check_armstrong(n) else "Not an Armstrong Number"

    else:
        result = "Please select an option"
        
    result_label.config(text=result)
        
        
Label(top, text="Enter Number:").grid(row=0, column=0)

entry = Entry(top)
entry.grid(row=0, column=1)

var = IntVar()

Radiobutton(top, text="Prime", variable=var, value=1).grid(row=1, column=0)
Radiobutton(top, text="Perfect", variable=var, value=2).grid(row=1, column=1)
Radiobutton(top, text="Armstrong", variable=var, value=3).grid(row=1, column=2)

Button(top, text="Check", command=check_number).grid(row=2, column=1)

result_label = Label(top, text="Result")
result_label.grid(row=3, column=0, columnspan=3)

top.mainloop()