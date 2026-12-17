import sqlite3

conn = sqlite3.connect("ombor.db")

cur = conn.cursor()

def Yaratish_Table():
    cur.execute("""
    Create table if not exists mahsulotlar(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    categoriya Varchar(60),
    nomi VARCHAR(100),
    soni INTEGER,
    narxi INTEGER,
    Kuni DateTime DEFAULT CURRENT_TIMESTAMP
    );
""")

conn.commit()
Yaratish_Table()