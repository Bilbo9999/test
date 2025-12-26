"""
PostgreSQL Database Connection Example

PostgreSQL is a powerful, open-source relational database.
Requires: pip install psycopg2-binary
"""

import psycopg2
from psycopg2 import sql
from psycopg2.extras import RealDictCursor


# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'mydb',
    'user': 'myuser',
    'password': 'mypassword'
}


def connect_postgresql_basic():
    """Basic PostgreSQL connection example"""
    try:
        # Connect to PostgreSQL
        conn = psycopg2.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            database=DB_CONFIG['database'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )

        # Create cursor
        cursor = conn.cursor()

        # Create table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                price DECIMAL(10, 2),
                stock INTEGER DEFAULT 0
            )
        ''')

        # Insert data
        cursor.execute(
            "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)",
            ("Laptop", 999.99, 10)
        )

        # Commit the transaction
        conn.commit()

        # Query data
        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()

        print("Products in database:")
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Price: ${row[2]}, Stock: {row[3]}")

        # Close cursor and connection
        cursor.close()
        conn.close()

    except psycopg2.Error as e:
        print(f"Database error: {e}")
    except Exception as e:
        print(f"Error: {e}")


def connect_postgresql_context_manager():
    """PostgreSQL connection using context manager (recommended)"""
    try:
        # Context manager automatically handles commit/rollback
        with psycopg2.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                # Insert multiple records
                products = [
                    ("Mouse", 25.99, 50),
                    ("Keyboard", 79.99, 30),
                    ("Monitor", 299.99, 15),
                ]

                cursor.executemany(
                    "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)",
                    products
                )

                # Query with WHERE clause
                cursor.execute(
                    "SELECT * FROM products WHERE price > %s ORDER BY price DESC",
                    (50.0,)
                )
                results = cursor.fetchall()

                print("\nProducts over $50:")
                for row in results:
                    print(f"  {row[1]} - ${row[2]}")

    except psycopg2.Error as e:
        print(f"Database error: {e}")


def connect_postgresql_dict_cursor():
    """PostgreSQL with dictionary cursor for named access"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)

        # Use RealDictCursor for dictionary-like access
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute("SELECT * FROM products LIMIT 3")
        rows = cursor.fetchall()

        print("\nProducts (dictionary access):")
        for row in rows:
            print(f"  {row['name']}: ${row['price']} ({row['stock']} in stock)")

        cursor.close()
        conn.close()

    except psycopg2.Error as e:
        print(f"Database error: {e}")


def connect_postgresql_connection_pool():
    """PostgreSQL with connection pooling for production use"""
    from psycopg2 import pool

    try:
        # Create connection pool
        connection_pool = pool.SimpleConnectionPool(
            minconn=1,
            maxconn=10,
            **DB_CONFIG
        )

        if connection_pool:
            print("\nConnection pool created successfully")

            # Get connection from pool
            conn = connection_pool.getconn()

            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM products")
            count = cursor.fetchone()[0]
            print(f"Total products in database: {count}")

            cursor.close()

            # Return connection to pool
            connection_pool.putconn(conn)

            # Close all connections in pool
            connection_pool.closeall()
            print("Connection pool closed")

    except psycopg2.Error as e:
        print(f"Database error: {e}")


if __name__ == "__main__":
    print("=== PostgreSQL Database Examples ===\n")
    print("Note: Make sure PostgreSQL is running and credentials are correct\n")

    print("1. Basic Connection:")
    connect_postgresql_basic()

    print("\n2. Context Manager (Best Practice):")
    connect_postgresql_context_manager()

    print("\n3. Dictionary Cursor:")
    connect_postgresql_dict_cursor()

    print("\n4. Connection Pooling:")
    connect_postgresql_connection_pool()

    print("\n✓ PostgreSQL examples completed!")
