cursor = None
try:
    from db_connection import conn
    from login import authenticate
    from balance import balance

    cursor = conn.cursor()
    user_number = authenticate()

    if user_number is None:
        print("Incorrect pin ")
    else:
        print("ATM System")
        cursor.execute(
            "Select name from accounts where account_number = (%s)", (user_number,)
        )
        name = cursor.fetchone()
        user = name[0]
        print("Welcome", user)
        while True:
            print("=" * 55)
            print("ATM MENU")
            print("=" * 55)
            print("1. Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. History")
            print("5. Logout")
            try:
                choice = int(input("Enter the number to perform :"))
            except ValueError:
                print("Choice must be an integer ")
                continue
            if choice > 5 or choice < 1:
                print("Choice not available")
                continue
            if choice == 1:
                print("=" * 55)
                print(" Account Balance")
                print("=" * 55)
                print(f"Account Number     :   {user_number}")
                print(f"Available Balance  :   {balance(user_number):.2f} ₹")

            elif choice == 2:
                pass
            elif choice == 3:
                pass
            elif choice == 4:
                pass
            elif choice == 5:
                print("Logging out...")
                break
finally:
    if cursor is not None:
        cursor.close()
