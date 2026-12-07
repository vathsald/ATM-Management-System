def authenticate():
    from db_connection import conn
    import bcrypt
    import getpass

    cursor = conn.cursor()
    try:
        account_number = input("Enter Account number:")
        cursor.execute(
            "Select account_number  from accounts where account_number = (%s);",
            (account_number,),
        )
        available = cursor.fetchone()

        if available is None:
            print("Invaild account number")
            return None
        else:
            cursor.execute(
                "Select pin_number from accounts where account_number = (%s)",
                (account_number,),
            )
            actual_pin = cursor.fetchone()
            ver_pin = actual_pin[0]
            pin = getpass.getpass("Enter your PIN number:")
            hashpin = bcrypt.checkpw(pin.encode("utf-8"), ver_pin.encode("utf-8"))
            if hashpin:
                print("Login Successful")
                return account_number
            else:
                print("Incorect Pin ")
                return None
    finally:

        cursor.close()
