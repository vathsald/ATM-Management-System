from db_connection import conn
import getpass
import bcrypt

cursor = conn.cursor()

name = input("Enter account name:").capitalize()

ph_no = input("Enter your Phone number:")
check_1 = ph_no.isdigit()

while not (ph_no.isdigit() and len(ph_no) == 10):
    print("Invalid phone number! Enter exactly 10 digits.")
    ph_no = input("Enter your Phone number:")
    check_1 = ph_no.isdigit()
    if len(ph_no) > 10:
        print("Number is too long")
    else:
        pass
pin_no = getpass.getpass(f"Enter 4 digit Pin for {name}:")
check_2 = pin_no.isdigit()

while not (pin_no.isdigit() and len(pin_no) == 4):
    print("Invalid PIN! Enter exactly 4 digits.")
    pin_no = getpass.getpass(f"Enter 4 digit PIN for {name}:")
    check_2 = pin_no.isdigit()
    if len(pin_no) > 4:
        print("Pin is too long")
    else:
        pass
hashed_pin = bcrypt.hashpw(pin_no.encode("utf-8"), bcrypt.gensalt())

cursor.execute(
    """Insert into accounts (name,phone,pin_number)
            values(%s,%s,%s)
""",
    (name, ph_no, hashed_pin),
)
account_number = cursor.lastrowid

conn.commit()

print("Account created successfully!")
print("Your Account Number:", account_number)

cursor.close()
conn.close()
