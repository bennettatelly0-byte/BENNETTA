def even_or_odd():
    try:
        number = int(input("Enter an integer: "))
        
        if number % 2 == 0:
            print(f"{number} is an EVEN number.")
        else:
            print(f"{number} is an ODD number.")

    except ValueError:
        print("Error: Please enter a valid INTEGER.")

# Run the function
even_or_odd()