import csv
import sqlite3

# 1. Connect sql database or create it
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create the users table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        age INTEGER
        
    )
''')
cursor.execute('PRAGMA table_info(users)')
columns = [column[1] for column in cursor.fetchall()]

if 'age' not in columns:
    cursor.execute('ALTER TABLE users ADD COLUMN age INTEGER')

# 2. Read the CSV file using DictReader
with open('user.csv', 'r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    
    # 3. Insert each row into the database
    for row in reader:
        cursor.execute(
            'INSERT OR IGNORE INTO users (name, email,age) VALUES (?, ?,?)',
            (row['name'], row['email'],row['age'])
        )

# 4. save changes
conn.commit()

# verify the inserted data
cursor.execute('SELECT * FROM users')
for user in cursor.fetchall():
    print(user)

# Close the connection
conn.close()