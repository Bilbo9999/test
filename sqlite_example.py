"""
SQLite Database Connection Example

SQLite is a lightweight, file-based database that comes built-in with Python.
No additional installation required!
"""

import sqlite3
from contextlib import closing


def connect_sqlite_basic():
    """Basic SQLite connection example"""
    # Connect to database (creates file if it doesn't exist)
    conn = sqlite3.connect('example.db')

    # Create a cursor object to execute SQL commands
    cursor = conn.cursor()

    # Create a table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            age INTEGER
        )
    ''')

    # Insert data
    cursor.execute(
        "INSERT OR IGNORE INTO users (name, email, age) VALUES (?, ?, ?)",
        ("Alice Smith", "alice@example.com", 30)
    )

    # Commit the transaction
    conn.commit()

    # Query data
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    print("Users in database:")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Age: {row[3]}")

    # Close the connection
    conn.close()


def connect_sqlite_context_manager():
    """SQLite connection using context manager (recommended)"""
    # Using context manager automatically handles commits and closes connection
    with closing(sqlite3.connect('example.db')) as conn:
        with closing(conn.cursor()) as cursor:
            # Insert multiple records
            users = [
                ("Bob Johnson", "bob@example.com", 25),
                ("Carol White", "carol@example.com", 35),
            ]

            cursor.executemany(
                "INSERT OR IGNORE INTO users (name, email, age) VALUES (?, ?, ?)",
                users
            )
            conn.commit()

            # Query with WHERE clause
            cursor.execute("SELECT * FROM users WHERE age > ?", (28,))
            results = cursor.fetchall()

            print("\nUsers older than 28:")
            for row in results:
                print(f"  {row[1]} - {row[2]}")


def connect_sqlite_row_factory():
    """SQLite with Row factory for dictionary-like access"""
    conn = sqlite3.connect('example.db')

    # Use Row factory to access columns by name
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users LIMIT 3")
    rows = cursor.fetchall()

    print("\nUsers (dictionary access):")
    for row in rows:
        print(f"  {row['name']} ({row['email']}) - Age: {row['age']}")

    conn.close()


if __name__ == "__main__":
    print("=== SQLite Database Examples ===\n")

    print("1. Basic Connection:")
    connect_sqlite_basic()

    print("\n2. Context Manager (Best Practice):")
    connect_sqlite_context_manager()

    print("\n3. Row Factory (Dictionary-like Access):")
    connect_sqlite_row_factory()

    print("\n✓ SQLite examples completed!")
