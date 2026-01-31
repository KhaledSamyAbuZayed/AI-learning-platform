import sqlite3
import os

os.makedirs("database", exist_ok=True)
db_path = os.path.join("database", "academic_platform.db")
conn = sqlite3.connect(db_path, check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    input TEXT,
    output TEXT
)
""")

def save_data(inp, out):
    cursor.execute("INSERT INTO logs (input, output) VALUES (?, ?)", (inp, out))
    conn.commit()
