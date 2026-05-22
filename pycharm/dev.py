def login_system():

    password = "python123"
    attempts = 3

    while attempts > 0:

        user = input("Enter password: ")

        if user == password:
            print("Access Granted")
            break

        else:
            attempts -= 1
            print("Wrong Password")
            print("Attempts left:", attempts)

    if attempts == 0:
        print("Account Locked")


login_system()