import sqlite3

def connect_db():
    return sqlite3.connect("database.db")

def creer_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS membres (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        prenom TEXT,
        date_inscription DATE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS activites (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        date TEXT,
        lieu TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS participations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        membre_id INTEGER,
        activite_id INTEGER,
        presence INTEGER
    )
    """)

    conn.commit()
    conn.close()
    print("✅ Tables créées")

if __name__ == "__main__":
    creer_tables()
