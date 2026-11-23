import math
import random

print("Welcome to calculator! +, -, *, /, **, S.R., Random, NewOP")
print("You can type 'quit' to halt the program.\n")

while True:
    operation = input("Please choose your operator: ").strip()
    if operation.lower() == "quit":
        print("Goodbye!")
        break

    if operation in ["+", "-", "*", "/", "**"]:
        try:
            num1 = float(input("Please type your first number: "))
            num2 = float(input("Please type your second number: "))

            if operation == "+":
                print("Result:", num1 + num2)
            elif operation == "-":
                print("Result:", num1 - num2)
            elif operation == "*":
                print("Result:", num1 * num2)
            elif operation == "/":
                if num2 == 0:
                    print("Cannot divide by zero.")
                else:
                    print("Result:", num1 / num2)
            elif operation == "**":
                print("Result:", num1 ** num2)
        except Exception as e:
            print("Error in calculation:", e)

    elif operation == "S.R.":
        try:
            squareroot = float(input("Please type your number: "))
            if squareroot < 0:
                print("Cannot take square root of a negative number.")
            else:
                print("Result:", math.sqrt(squareroot))
        except Exception as e:
            print("Error:", e)

    elif operation == "Random":
        try:
            datachoice = input("If you want a decimal number type 1. If integer type 2: ")
            if datachoice == "1":
                par1dec = float(input("Enter 1st number parameter: "))
                par2dec = float(input("Enter 2nd number parameter: "))
                dec_rand_ans = random.uniform(float(par1dec), float(par2dec))
                print("Your random decimal number is", dec_rand_ans)
            if datachoice == "2":
                par1int = int(input("Enter 1st number parameter: "))
                par2int = int(input("Enter 2nd number parameter: "))
                int_rand_ans = random.randint(int(par1int), int(par2int))
                print("Your random integer number is", int_rand_ans)
        except Exception as e:
            print("Error generating random number:", e)

    elif operation == "NewOP":
        try:
            newmath = input("Give operation or constant from W3Schools math module page: ")
            item = getattr(math, newmath)

            if callable(item):
                arguments = int(input("How many arguments does this function need? (0, 1 or 2): "))
                if arguments == 1:
                    x = float(input("Enter the number: "))
                    result = item(x)
                elif arguments == 2:
                    x = float(input("Enter the first number: "))
                    y = float(input("Enter the second number: "))
                    result = item(x, y)
                elif arguments == 0:
                    result = item()
                else:
                    print("Only 0, 1 or 2 arguments are supported.")
                    continue
                print(f"Result: {result}")
            else:
                # It's a constant like pi, e, tau, etc.
                print(f"Value: {item}")
        except AttributeError:
            print("That function or constant does not exist in the math module.")
        except Exception as e:
            print(f"An error occurred: {e}")

    else:
        print("Unknown operation.")
