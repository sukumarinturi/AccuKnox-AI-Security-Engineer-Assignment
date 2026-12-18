import csv
import sqlite3

with open("users.csv", "r") as file:
    reader = csv.DictReader(file)

    for user in reader:
        print(user)


conn = sqlite3.connect("users.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

with open("users.csv", "r") as file:
    reader = csv.DictReader(file)

    for user in reader:
        name = user["name"]
        email = user["email"]
        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (name, email)
        )
conn.commit()
cursor.execute("SELECT * FROM users")
records = cursor.fetchall()

print("Stored Database Records:")

for record in records:
    print(record)
conn.close()

print("Database and table created successfully")