import sqlite3

DB_FILE = "ghatwatch.db"


def create_table():
    connection = sqlite3.connect(DB_FILE)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            town TEXT NOT NULL,
            date TEXT NOT NULL,
            flow REAL NOT NULL,
            PRIMARY KEY (town, date)
        )
    """)
    connection.commit()
    connection.close()


create_table()
print("Database is ready")

def save_reading(town, date, flow):
    connection = sqlite3.connect(DB_FILE)
    connection.execute(
        "INSERT OR REPLACE INTO readings VALUES (?, ?, ?)",
        (town, date, flow),
    )
    connection.commit()
    connection.close()


def get_readings():
    connection = sqlite3.connect(DB_FILE)
    rows = connection.execute("SELECT town, date, flow FROM readings").fetchall()
    connection.close()
    return rows


create_table()
save_reading("Haridwar", "2026-12-25", 198.53)
save_reading("Haridwar", "2026-12-24", 199.10)
print(get_readings())