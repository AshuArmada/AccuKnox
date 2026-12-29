import sqlite3
import requests

# 1. fetch data from api
url = "https://openlibrary.org/subjects/python.json?limit=10"
response = requests.get(url, timeout=10)

if response.status_code != 200:
    print(f"Failed to fetch data. Status code: {response.status_code}")
    exit()

data = response.json()
books = data.get("works", [])

# 2. create connection and connect to db
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        pub_year INTEGER
    )
''')

# 3. insert the data in tables
for book in books:
    title = book.get("title", "Unknown")
    authors = book.get("authors", [])
    author = authors[0].get("name", "Unknown") if authors else "Unknown"
    pub_year = book.get("first_publish_year")

    cursor.execute(
        """INSERT INTO books (title, author, pub_year)
           SELECT ?, ?, ? WHERE NOT EXISTS (
               SELECT 1 FROM books
               WHERE title = ? AND author = ? AND pub_year IS ?
           )""",
        (title, author, pub_year, title, author, pub_year)
    )

conn.commit()

# 4. display the table
cursor.execute("SELECT * FROM books")
print("Books saved in database:\n")
for row in cursor.fetchall():
    print(row)

# Close the connection
conn.close()
