def calculator():
    try:
        # Get first number
        num1 = float(input("Enter the first number: "))

        # Get second number
        num2 = float(input("Enter the second number: "))

    except ValueError:
        print("Error: You must enter a valid number.")
        return  # stop the function and exit

    # Show operator options
    print("\nChoose an operator:")
    print("1. + (Addition)")
    print("2. - (Subtraction)")
    print("3. * (Multiplication)")
    print("4. / (Division)")

    operator = input("Enter the operator symbol (+, -, *, /): ")

    # Perform calculation with error handling
    try:
        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            # Check division by zero
            if num2 == 0:
                print("Error: Cannot divide by zero.")
                return
            result = num1 / num2

        else:
            print("Error: Invalid operator selected.")
            return

        print(f"\nResult: {result}")

    except Exception as e:
        print("An unexpected error occurred:", e)

# Run the calculator
calculator()