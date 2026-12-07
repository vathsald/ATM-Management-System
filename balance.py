from db_connection import conn


def balance(account_number):
    try:
        cursor = conn.cursor()

        cursor.execute(
            "Select balance from accounts where account_number = (%s)",
            (account_number,),
        )
        storage = cursor.fetchone()
        return storage[0]

    finally:
        cursor.close()
