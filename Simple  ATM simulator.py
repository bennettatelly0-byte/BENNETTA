def atm_simulator():
    correct_pin = "1234"     # You can change this PIN
    balance = 1000.00        # Starting balance
    attempts = 3             # Number of PIN attempts allowed

    # --- PIN VERIFICATION ---
    while attempts > 0:
        pin = input("Please enter your PIN: ")

        if pin == correct_pin:
            print("\nAccess Granted!\n")
            break
        else:
            attempts -= 1
            print(f"Incorrect PIN. Attempts left: {attempts}")

    # If user runs out of attempts
    if attempts == 0:
        print("\nYour card has been blocked. Try again later.")
        return

    # --- MAIN ATM MENU ---
    while True:
        print("====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print("======================")

        choice = input("Choose an option (1-4): ")

        # OPTION 1: CHECK BALANCE
        if choice == "1":
            print(f"\nYour current balance is: R{balance:.2f}\n")

        # OPTION 2: DEPOSIT
        elif choice == "2":
            try:
                amount = float(input("Enter amount to deposit: R"))
                if amount <= 0:
                    print("Invalid amount. Please enter a positive number.\n")
                else:
                    balance += amount
                    print(f"Deposit successful! New balance: R{balance:.2f}\n")
            except ValueError:
                print("Error: Please enter a valid number.\n")

        # OPTION 3: WITHDRAW
        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: R"))
                if amount <= 0:
                    print("Invalid amount. Please enter a positive number.\n")

                elif amount > balance:
                    print("Insufficient funds.\n")

                else:
                    balance -= amount
                    print(f"Withdrawal successful! New balance: R{balance:.2f}\n")

            except ValueError:
                print("Error: Please enter a valid number.\n")

        # OPTION 4: EXIT
        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid option. Please choose between 1 and 4.\n")


# Run the ATM program
atm_simulator()