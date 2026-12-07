import mysql.connector

conn = mysql.connector.connect(
    host="localhost", user="root", password="toor", port=3306, database="atm_system"
)
if conn.is_connected():
    print("Connected to MySQL successfully!")
