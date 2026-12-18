import requests
import sqlite3

url="https://openlibrary.org/search.json"

response = requests.get(
    url,
    params={"q" : "python","limit" : 10},
    timeout=30
)

response.raise_for_status()

data=response.json()

books=data["docs"]

print(books)

conn = sqlite3.connect("books.db")

cursor =conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS books(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
author TEXT,
publication_year INTEGER,
UNIQUE(title, author)

)

""")
conn.commit()

print("Database and table created successfully")

for book in books:

    title=book.get("title","Unknown")

    author = ",".join(
        book.get("author_name",["Unknown"])

    )

    year = book.get("first_publish_year")

    cursor.execute("""
    INSERT OR IGNORE INTO books
    (title, author, publication_year)
    VALUES (?, ?, ?)
    """,(title, author, year))

    conn.commit()

print("Book data inserted successfully")