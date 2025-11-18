# Login stimulus system

# Declare correct credentials
Correct_username = "Bennetta"
correct_password = "Sambo2000"

# Allow up to 3 login attempts
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    if username == Correct_username and password == correct_password:
        print("Login successful! welcome.")
    break
else:
    attempts += 1
print(f" Incorrect Credentials. Attempts left: {max_attempts - attempts}")

if attempts == max_attempts:
    print(" Too many failed attempts. Access denied.")
