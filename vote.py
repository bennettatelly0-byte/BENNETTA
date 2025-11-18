try: # the blocks of the code below
    num = int(input("Enter a number: ")) # accept int as input
    print("The square is:", num ** 2) # take the user input to the exponent 2
except ValueError: # exception and error handling
    print("please enter a valid number!")
    