import sqlite3

connection = sqlite3.connect('fundingdb.db')

cursor = connection.cursor()

cursor.execute('''
        CREATE TABLE IF NOT EXISTS funding(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(255),
            courseid INTEGER,
            amount INTEGER,
            payment_type VARCHAR(255),
            date DATE
        )   
''')
print("Database and Table Created Successfuly!")