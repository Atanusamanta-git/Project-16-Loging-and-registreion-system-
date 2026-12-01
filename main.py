# #Loging and Registretion System #

def register():
    print("\n--- Registration ---")
    username = input("Enter Your Username: ").strip()
    password = input("Enter Your Password: ").strip()
    
    # Check if the username already exists
    try:
        with open("users.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 2:
                    saved_username = data[0]
                    if saved_username == username:
                        print("User Name Already Exists!")
                        return
    except FileNotFoundError:
        # If file doesn't exist yet, we can skip checking and proceed to create it
        pass

    # Save the new user
    with open("users.txt", "a") as file:
        file.write(f"{username},{password}\n")
    print("Registration Successfully!")


def login():
    print("\n--- Login ---")
    username = input("Enter Your Username: ").strip()
    password = input("Enter Your Password: ").strip()
    
    try:
        with open("users.txt", "r") as file:
            # Read through every registered account line-by-line
            for line in file:
                data = line.strip().split(",")
                if len(data) == 2:
                    saved_username = data[0]
                    saved_password = data[1]
                    
                    # Verify credentials
                    if saved_username == username and saved_password == password:
                        print("Login Successfully!")
                        print(f"Welcome, {username}!")
                        return
                        
            # If the loop finishes without returning, credentials didn't match
            print("Incorrect username or password!")
            
    except FileNotFoundError:
        print("No registered user found. Please register first.")


# Main Program
while True:
    print("\n====== Login & Registration System ======")
    print("1. register")
    print("2. login")
    print("3. Exit")
    
    choice = input("Enter Your Choice: ").strip()
    
    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Exit This System. Thank You!")
        break
    else:
        print("Invalid choice, please select 1, 2, or 3.")
