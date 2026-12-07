from db_connection import conn
import login

cursor = conn.cursor()
user_number = login.account_number
print("ATM System")
cursor.execute("Select name from account where account_number = (%s)", (user_number,))
user = cursor.fetchone
print("Welcome", user)

print("------------------------------ATM MENU----------------------------")
print("1. Balance")
print("2. Deposit")
print("3. Withdraw")
print("4. History")
print("5. Logout")
try:
    choice = int(input("Enter the number to perform "))
except:
    print("Choice must be an integer ")
while True:
    if choice == 1:
        pass
