# Question 1 -  Basic Calculator
def addition(a, b):
    return f"Result: {a + b}"

def subtraction(a, b):
    return f"Result: {a - b}"

def multiplication(a, b):
    return f"Result: {a * b}"

def division(a, b):
    if b != 0:
        return f"Result: {a / b}"
    return "Error: Cannot divide by zero"

while True:
    try:
        first_number = int(input("Enter first number: "))
        second_number = int(input("Enter second number: "))
     
        choice = input("Choose operation (+, -, *, /) or 'exit' to quit: ")

        if choice == "+":
            print(addition(first_number, second_number))
        elif choice == "-":
            print(subtraction(first_number, second_number))
        elif choice == "*":
            print(multiplication(first_number, second_number))
        elif choice == "/":
            print(division(first_number, second_number))
        elif choice == "exit":
            print("Exiting calculator... Goodbye!")
            break 
        else:
            print("Input Correct Option")
    except ValueError as ve:
        print("Input numbers only")





# Question 2 - Code completion
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Goodbye!")
        break        # break out of loop
    
    num = int(user_input)   # convert to integer
    
    if num % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")





# Question 3 - Fixing Error in code
while True:
    age = input("Enter your age (or type exit to quit): ")
    if age == "exit":
        print("Goodbye!")
        break 

    try:
        new_age = int(age)
        if new_age >= 18:
            print("You can vote")
        else:
            print("You cannot vote")
    except:
        print("Invalid input. Please enter a number.")