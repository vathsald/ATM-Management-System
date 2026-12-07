from db_connection import conn

cursor = None


def deposit(account_number):
    try:
        damount = float(input("Enter the amount to Deposit:"))
        check1 = damount.isdigit()
        if check1 is True and damount > 0:
            cursor = conn.cursor()
            cursor.execute(
                "Update accounts set balance = balance + (%s) where account_number = (%s)",
                (damount, account_number),
            )
            cursor.execute(
                "Select balance from accounts where account_number = (%s)",
                (account_number,),
            )
            new_balance = cursor.fetchone()
            conn.commit()
            return new_balance[0]
        else:
            print("Invalid amount!")
    except ValueError:
        print("Transaction failed")
    finally:
        if cursor is None:
            cursor.close()
