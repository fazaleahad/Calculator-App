history = []

def add():
    a=float(input("Enter 1st number : "))
    b=float(input("Enter 2nd number : "))
    sum = a+b
    print("Sum = " , sum)
    history.append(f"{a} + {b} = {sum}")


def sub():
    a=float(input("Enter 1st number : "))
    b=float(input("Enter 2nd number : "))
    sub = a-b
    print("Subtract = " , sub)
    history.append(f"{a} - {b} = {sub}")

def multiply():
    a=float(input("Enter 1st number : "))
    b=float(input("Enter 2nd number : "))
    mul = a*b
    print("Multiplication = " , mul)
    history.append(f"{a} * {b} = {mul}")


def division():
    a=float(input("Enter 1st number : "))
    b=float(input("Enter 2nd number : "))
    if b != 0:
        div = a / b
        print("Division =", div)
        history.append(f"{a} / {b} = {div}")
    else:
        print("Cannot divide by zero")


def modulus():
    a = float(input("Enter 1st number: "))
    b = float(input("Enter 2nd number: "))

    if b != 0:
        modu = a % b
        print("Remainder =", modu)

        history.append(f"{a} % {b} = {modu}")

    else:
        print("Cannot calculate modulus by zero!")



def power():
    a=float(input("Enter 1st number : "))
    b=float(input("Enter 2nd number : "))
    pow = a**b
    print("Power = " , pow)
    history.append(f"{a} ** {b} = {pow}")

def showHistory():
    print("\n--- Previous Calculations ---")
    if len(history) == 0:
        print("No calculations perform.")
    else:
        for item in history:
            print(item)


while True:
    # Display menu
    print("\nCalculator")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")
    print("6.Power")
    print("7. View History")
    print("8.Exit")

    try:
        user = int(input("Enter your choice : "))
        
        if user == 1:
            print("You selected Addition")
            add()
        elif user == 2:
            print("You selected Subtraction")
            sub()
        elif user == 3:
            print("You selected Multiplication")
            multiply()
        elif user == 4:
            print("You selected Division")
            division()
        elif user == 5:
            print("You selected Modulus")
            modulus()
        elif user == 6:
            print("You selected Power")
            power()
        elif user == 7:
            showHistory()
        elif user == 8:
            print("Program Exit!")
            break
        else:
            print("Invalid choice! Put number from 1 to 8.")

    except ValueError:
        print("Please enter a valid number : ")
