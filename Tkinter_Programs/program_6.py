# Write Python GUI program to accept a number n and 
# check whether it is Prime, Perfect or Armstrong number or not. 
# Specify three radio buttons. 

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

    if choice == 1:
        result = "Prime Number" if check_prime(n) else "Not a Prime Number"

    elif choice == 2:
        result = "Perfect Number" if check_perfect(n) else "Not a Perfect Number"

    elif choice == 3:
        result = "Armstrong Number" if check_armstrong(n) else "Not an Armstrong Number"

    else:
        result = "Please select an option"