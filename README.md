# Python Database Connection Guide

A comprehensive guide showing how to connect to different databases in Python, with examples for SQLite, PostgreSQL, MySQL, and SQLAlchemy ORM.

## Table of Contents

- [Installation](#installation)
- [Database Types](#database-types)
- [Quick Start](#quick-start)
- [Examples](#examples)
- [Best Practices](#best-practices)
- [Connection Strings](#connection-strings)

## Installation

Install the required database drivers:

```bash
# Install all dependencies
pip install -r requirements.txt

# Or install individually:
pip install psycopg2-binary      # PostgreSQL
pip install mysql-connector-python  # MySQL
pip install SQLAlchemy           # ORM (optional)
```

Note: SQLite comes built-in with Python, no installation needed!

## Database Types

### 1. SQLite
- **File-based database** (no server required)
- Built into Python standard library
- Perfect for development, testing, and small applications
- Example file: `sqlite_example.py`

### 2. PostgreSQL
- **Powerful open-source database**
- Great for production applications
- Requires PostgreSQL server running
- Example file: `postgresql_example.py`

### 3. MySQL
- **Popular open-source database**
- Widely used in web applications
- Requires MySQL server running
- Example file: `mysql_example.py`

### 4. SQLAlchemy (ORM)
- **Database abstraction layer**
- Works with SQLite, PostgreSQL, MySQL, and more
- Object-Relational Mapping for cleaner code
- Example file: `sqlalchemy_example.py`

## Quick Start

### SQLite (Easiest - No Setup Required)

```python
import sqlite3

# Connect to database (creates file if doesn't exist)
conn = sqlite3.connect('mydatabase.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT
    )
''')

# Insert data
cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)",
               ("Alice", "alice@example.com"))
conn.commit()

# Query data
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())

conn.close()
```

### PostgreSQL

```python
import psycopg2

# Connect to database
conn = psycopg2.connect(
    host="localhost",
    database="mydb",
    user="myuser",
    password="mypassword"
)

cursor = conn.cursor()
cursor.execute("SELECT version();")
print(cursor.fetchone())

conn.close()
```

### MySQL

```python
import mysql.connector

# Connect to database
conn = mysql.connector.connect(
    host="localhost",
    database="mydb",
    user="myuser",
    password="mypassword"
)

cursor = conn.cursor()
cursor.execute("SELECT DATABASE();")
print(cursor.fetchone())

conn.close()
```

### SQLAlchemy ORM

```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(100))

# Create engine and session
engine = create_engine('sqlite:///mydatabase.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Add user
user = User(name="Alice", email="alice@example.com")
session.add(user)
session.commit()

# Query users
users = session.query(User).all()
for user in users:
    print(user.name, user.email)

session.close()
```

## Examples

Run any of the example files to see different connection patterns:

```bash
# SQLite examples (no setup required)
python sqlite_example.py

# PostgreSQL examples (requires PostgreSQL running)
python postgresql_example.py

# MySQL examples (requires MySQL running)
python mysql_example.py

# SQLAlchemy ORM examples
python sqlalchemy_example.py
```

Each example file demonstrates:
- Basic connection
- Context managers (best practice)
- Inserting data
- Querying data
- Dictionary/named access
- Connection pooling (where applicable)

## Best Practices

### 1. Use Context Managers

Always use context managers to ensure connections are properly closed:

```python
# Good
with sqlite3.connect('db.db') as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")

# Avoid
conn = sqlite3.connect('db.db')
cursor.execute("SELECT * FROM users")
conn.close()  # Might not execute if error occurs
```

### 2. Use Parameterized Queries

Prevent SQL injection by using parameterized queries:

```python
# Good - Safe from SQL injection
cursor.execute("SELECT * FROM users WHERE email = ?", (user_email,))

# Bad - Vulnerable to SQL injection
cursor.execute(f"SELECT * FROM users WHERE email = '{user_email}'")
```

### 3. Handle Exceptions

Always handle database exceptions:

```python
try:
    conn = psycopg2.connect(**db_config)
    # ... database operations
except psycopg2.Error as e:
    print(f"Database error: {e}")
finally:
    if conn:
        conn.close()
```

### 4. Use Connection Pooling for Production

For applications with many concurrent connections:

```python
from psycopg2 import pool

connection_pool = pool.SimpleConnectionPool(
    minconn=1,
    maxconn=10,
    **db_config
)
```

### 5. Store Credentials Securely

Never hardcode credentials. Use environment variables:

```python
import os

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD')
}
```

## Connection Strings

### SQLite
```python
# File-based
'sqlite:///path/to/database.db'

# In-memory (temporary)
'sqlite:///:memory:'
```

### PostgreSQL
```python
# Basic format
'postgresql://username:password@host:port/database'

# Example
'postgresql://myuser:mypass@localhost:5432/mydb'

# With psycopg2
psycopg2.connect(
    host='localhost',
    port=5432,
    database='mydb',
    user='myuser',
    password='mypass'
)
```

### MySQL
```python
# Basic format
'mysql://username:password@host:port/database'

# With mysql-connector
mysql.connector.connect(
    host='localhost',
    port=3306,
    database='mydb',
    user='myuser',
    password='mypass'
)

# SQLAlchemy format
'mysql+mysqlconnector://user:pass@localhost:3306/mydb'
```

## Common Operations

### Creating Tables

```python
# SQLite/PostgreSQL/MySQL (similar syntax)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        price REAL
    )
''')
```

### Inserting Data

```python
# Single insert
cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)",
               ("Laptop", 999.99))

# Multiple inserts
products = [("Mouse", 25.99), ("Keyboard", 79.99)]
cursor.executemany("INSERT INTO products (name, price) VALUES (?, ?)",
                   products)
```

### Querying Data

```python
# Fetch all
cursor.execute("SELECT * FROM products")
rows = cursor.fetchall()

# Fetch one
cursor.execute("SELECT * FROM products WHERE id = ?", (1,))
row = cursor.fetchone()

# Fetch with limit
cursor.execute("SELECT * FROM products LIMIT 10")
rows = cursor.fetchmany(10)
```

### Updating Data

```python
cursor.execute("UPDATE products SET price = ? WHERE name = ?",
               (899.99, "Laptop"))
conn.commit()
```

### Deleting Data

```python
cursor.execute("DELETE FROM products WHERE id = ?", (1,))
conn.commit()
```

## Troubleshooting

### SQLite
- **Database is locked**: Close other connections or use `timeout` parameter
- **No such table**: Make sure table is created before querying

### PostgreSQL
- **Connection refused**: Ensure PostgreSQL server is running
- **Authentication failed**: Check username/password in pg_hba.conf
- **Database does not exist**: Create database first: `createdb mydb`

### MySQL
- **Access denied**: Check user privileges with `GRANT ALL`
- **Can't connect**: Verify MySQL is running on correct port
- **Unknown database**: Create database: `CREATE DATABASE mydb;`

## Resources

- [SQLite Documentation](https://docs.python.org/3/library/sqlite3.html)
- [Psycopg2 Documentation](https://www.psycopg.org/docs/)
- [MySQL Connector Python](https://dev.mysql.com/doc/connector-python/en/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)

## License

This project is open source and available for educational purposes.
