#imports
from arts import calculator_logo as logo

#functions
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

def operate(n1, n2, op):
    return operations[op](n1, n2)

#variables
operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }

#input data
def calculator():
    should_countinue = 'y'
    print(logo)
    num1 = float(input("What's the first number?: "))
    while should_countinue.lower() == 'y':
        operator = input("+\n-\n*\n/\nPick an operation: ")
        num2 = float(input("What's the next number?: "))
        answer = operate(num1, num2, operator)
        print(f"{num1} {operator} {num2} = {answer}")
        should_countinue = input(f"Type 'y' to continue calculating with {answer}, Type 'n' to start a new calculation\nType 'e' to exit the calculator: ")
        if should_countinue.lower() == 'y':
            num1 = answer
        elif should_countinue.lower() == 'n':
            print("\n"*20)
            calculator()
        else:
            print("Goodbye!")
            break

calculator()