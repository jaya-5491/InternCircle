
def calculator():
    while True:
        try:
            num1 = float(input("\nEnter first number: "))
            num2 = float(input("Enter second number: "))
            break
        except ValueError:
            print("Invalid input! Enter numbers only.")

    while True:
        print("\n--- BASIC CALCULATOR ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = input("Choose an operation: ")

        if choice == "1":
            print("Result:", num1 + num2)
            break
        elif choice == "2":
            print("Result:", num1 - num2)
            break
        elif choice == "3":
            print("Result:", num1 * num2)
            break
        elif choice == "4":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Cannot divide by zero!")
                continue
            break
        else:
            print("Invalid choice! Try again.")


def unit_converter():
    while True:
        print("\n--- UNIT CONVERTER ---")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")

        choice = input("Choose conversion: ")

        if choice not in ["1", "2"]:
            print("Invalid choice! Try again.")
            continue

        try:
            value = float(input("Enter value: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if choice == "1":
            print("Miles:", value * 0.621371)
        else:
            print("Fahrenheit:", (value * 9/5) + 32)

        break


while True:
    print("\n===== MAIN MENU =====")
    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Exit")

    main_choice = input("Choose an option: ")

    if main_choice == "1":
        calculator()
    elif main_choice == "2":
        unit_converter()
    elif main_choice == "3":
        print("Thank you for using the program!")
        break
    else:
        print("Invalid choice! Please try again.")
