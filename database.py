import sqlite3

conn = sqlite3.connect("transactions.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    v1 REAL,
    v2 REAL,
    v3 REAL,
    v4 REAL,
    prediction TEXT
)
""")

conn.commit()
conn.close()

print("Database initialized.")
