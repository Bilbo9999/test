"""
MySQL Database Connection Example

MySQL is a popular open-source relational database.
Requires: pip install mysql-connector-python
"""

import mysql.connector
from mysql.connector import Error


# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'database': 'mydb',
    'user': 'myuser',
    'password': 'mypassword'
}


def connect_mysql_basic():
    """Basic MySQL connection example"""
    try:
        # Connect to MySQL
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            database=DB_CONFIG['database'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )

        if conn.is_connected():
            print(f"Connected to MySQL Server version {conn.get_server_info()}")

            # Create cursor
            cursor = conn.cursor()

            # Create table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS employees (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    department VARCHAR(50),
                    salary DECIMAL(10, 2)
                )
            ''')

            # Insert data
            cursor.execute(
                "INSERT INTO employees (name, department, salary) VALUES (%s, %s, %s)",
                ("John Doe", "Engineering", 75000.00)
            )

            # Commit the transaction
            conn.commit()

            # Query data
            cursor.execute("SELECT * FROM employees")
            rows = cursor.fetchall()

            print("\nEmployees in database:")
            for row in rows:
                print(f"ID: {row[0]}, Name: {row[1]}, Dept: {row[2]}, Salary: ${row[3]}")

            # Close cursor and connection
            cursor.close()
            conn.close()
            print("\nMySQL connection closed")

    except Error as e:
        print(f"Error connecting to MySQL: {e}")


def connect_mysql_context_manager():
    """MySQL connection using context manager (recommended)"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)

        if conn.is_connected():
            cursor = conn.cursor()

            # Insert multiple records
            employees = [
                ("Jane Smith", "Marketing", 65000.00),
                ("Bob Wilson", "Engineering", 80000.00),
                ("Sarah Brown", "HR", 60000.00),
            ]

            cursor.executemany(
                "INSERT INTO employees (name, department, salary) VALUES (%s, %s, %s)",
                employees
            )
            conn.commit()

            # Query with WHERE clause
            cursor.execute(
                "SELECT * FROM employees WHERE salary > %s ORDER BY salary DESC",
                (70000.00,)
            )
            results = cursor.fetchall()

            print("\nEmployees with salary > $70,000:")
            for row in results:
                print(f"  {row[1]} ({row[2]}) - ${row[3]}")

            cursor.close()
            conn.close()

    except Error as e:
        print(f"Error: {e}")


def connect_mysql_dict_cursor():
    """MySQL with dictionary cursor for named access"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)

        if conn.is_connected():
            # Use dictionary=True for dictionary-like access
            cursor = conn.cursor(dictionary=True)

            cursor.execute("SELECT * FROM employees LIMIT 3")
            rows = cursor.fetchall()

            print("\nEmployees (dictionary access):")
            for row in rows:
                print(f"  {row['name']} - {row['department']} (${row['salary']})")

            cursor.close()
            conn.close()

    except Error as e:
        print(f"Error: {e}")


def connect_mysql_with_pool():
    """MySQL with connection pooling for better performance"""
    from mysql.connector import pooling

    try:
        # Create connection pool
        connection_pool = pooling.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=5,
            pool_reset_session=True,
            **DB_CONFIG
        )

        print("\nConnection pool created successfully")

        # Get connection from pool
        conn = connection_pool.get_connection()

        if conn.is_connected():
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM employees")
            count = cursor.fetchone()[0]
            print(f"Total employees in database: {count}")

            cursor.close()
            conn.close()
            print("Connection returned to pool")

    except Error as e:
        print(f"Error: {e}")


def connect_mysql_prepared_statements():
    """MySQL with prepared statements for security"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)

        if conn.is_connected():
            cursor = conn.cursor(prepared=True)

            # Prepared statement (safer against SQL injection)
            query = "SELECT * FROM employees WHERE department = %s"
            department = ("Engineering",)

            cursor.execute(query, department)
            results = cursor.fetchall()

            print("\nEngineering Department Employees:")
            for row in results:
                print(f"  {row[1]} - ${row[3]}")

            cursor.close()
            conn.close()

    except Error as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("=== MySQL Database Examples ===\n")
    print("Note: Make sure MySQL is running and credentials are correct\n")

    print("1. Basic Connection:")
    connect_mysql_basic()

    print("\n2. Context Manager:")
    connect_mysql_context_manager()

    print("\n3. Dictionary Cursor:")
    connect_mysql_dict_cursor()

    print("\n4. Connection Pooling:")
    connect_mysql_with_pool()

    print("\n5. Prepared Statements:")
    connect_mysql_prepared_statements()

    print("\n✓ MySQL examples completed!")
