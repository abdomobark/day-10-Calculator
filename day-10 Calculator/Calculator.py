# --- Calculator Functions ---
def add(num1, num2):
    return num1 + num2

def sub(num1, num2):
    return num1 - num2

def multi(num1, num2):
    return num1 * num2

def div(num1, num2):
    return num1 / num2  # Note: no error handling for division by zero


# Dictionary that maps operator symbols to their corresponding functions
operations = {"+": add, "-": sub, "*": multi, "/": div}

# --- ASCII Art Calculator Display ---
print(""" ___________________
|  _________________  |
| | 00              | | 
| |_________________| |
|  ___  ___  ___   ___|
| | 7 | | 8 | | 9 | ÷ |
| |___| |___| |___|___|
| | 4 | | 5 | | 6 | × |
| |___| |___| |___|___|
| | 1 | | 2 | | 3 | - |
| |___| |___| |___|___|
| | 0 | | . | | = | + |
| |___| |___| |___|___|
|_____________________|
""")

# Flag to keep the calculator running
keep_running = True

# Ask the user for the first number
first_number = float(input("Enter the first number: "))

# --- Main Loop ---
while keep_running:

    # Show available operators
    for operator in operations:
        print(operator)

    # Ask the user to choose an operator
    operator = input("Choose an operator: ")

    # Ask for the second number
    second_number = float(input("Enter the second number: "))

    # Perform the calculation using the chosen operator
    result = operations[operator](first_number, second_number)

    # Display the result
    print(result)

    # Ask the user what to do next
    choice = input(
        f"Do you want to continue with {result}? "
        "(Z = continue, Y = start a new calculation, N = quit): "
    ).lower()

    # Handle user choices
    if choice == "n":          # Quit
        keep_running = False

    elif choice == "z":        # Continue with current result
        first_number = result

    elif choice == "y":        # Start a new calculation
        first_number = float(input("Enter the first number: "))
