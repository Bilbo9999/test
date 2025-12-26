"""
SQLAlchemy ORM Example

SQLAlchemy is a powerful SQL toolkit and Object-Relational Mapping (ORM) library.
Requires: pip install SQLAlchemy
"""

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Create base class for declarative models
Base = declarative_base()


# Define a model
class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    author = Column(String(100), nullable=False)
    price = Column(Float)

    def __repr__(self):
        return f"<Book(title='{self.title}', author='{self.author}', price=${self.price})>"


def connect_sqlalchemy_sqlite():
    """SQLAlchemy with SQLite (easiest to get started)"""
    # Create engine (SQLite in-memory database)
    engine = create_engine('sqlite:///books.db', echo=False)

    # Create all tables
    Base.metadata.create_all(engine)

    # Create session
    Session = sessionmaker(bind=engine)
    session = Session()

    # Insert data
    book1 = Book(title="Python Crash Course", author="Eric Matthes", price=39.99)
    book2 = Book(title="Automate the Boring Stuff", author="Al Sweigart", price=29.99)

    session.add(book1)
    session.add(book2)
    session.commit()

    # Query data
    books = session.query(Book).all()
    print("All books in database:")
    for book in books:
        print(f"  {book.title} by {book.author} - ${book.price}")

    # Query with filter
    expensive_books = session.query(Book).filter(Book.price > 30).all()
    print("\nBooks over $30:")
    for book in expensive_books:
        print(f"  {book.title} - ${book.price}")

    # Update a record
    book_to_update = session.query(Book).filter_by(title="Python Crash Course").first()
    if book_to_update:
        book_to_update.price = 34.99
        session.commit()
        print(f"\nUpdated price for '{book_to_update.title}' to ${book_to_update.price}")

    # Delete a record
    # book_to_delete = session.query(Book).filter_by(title="Some Book").first()
    # if book_to_delete:
    #     session.delete(book_to_delete)
    #     session.commit()

    session.close()


def connect_sqlalchemy_postgresql():
    """SQLAlchemy with PostgreSQL"""
    # Connection string format: postgresql://user:password@host:port/database
    connection_string = 'postgresql://myuser:mypassword@localhost:5432/mydb'

    try:
        engine = create_engine(connection_string, echo=False)
        Base.metadata.create_all(engine)

        Session = sessionmaker(bind=engine)
        session = Session()

        # Add some books
        books = [
            Book(title="Learning Python", author="Mark Lutz", price=59.99),
            Book(title="Fluent Python", author="Luciano Ramalho", price=49.99),
        ]

        session.add_all(books)
        session.commit()

        # Query
        all_books = session.query(Book).all()
        print("\nPostgreSQL - All books:")
        for book in all_books:
            print(f"  {book}")

        session.close()

    except Exception as e:
        print(f"PostgreSQL connection error: {e}")


def connect_sqlalchemy_mysql():
    """SQLAlchemy with MySQL"""
    # Connection string format: mysql+mysqlconnector://user:password@host:port/database
    connection_string = 'mysql+mysqlconnector://myuser:mypassword@localhost:3306/mydb'

    try:
        engine = create_engine(connection_string, echo=False)
        Base.metadata.create_all(engine)

        Session = sessionmaker(bind=engine)
        session = Session()

        # Add a book
        book = Book(title="MySQL for Developers", author="Rick Silva", price=44.99)
        session.add(book)
        session.commit()

        # Count total books
        count = session.query(Book).count()
        print(f"\nMySQL - Total books in database: {count}")

        session.close()

    except Exception as e:
        print(f"MySQL connection error: {e}")


def sqlalchemy_advanced_queries():
    """Advanced SQLAlchemy query examples"""
    engine = create_engine('sqlite:///books.db', echo=False)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Order by
    books_sorted = session.query(Book).order_by(Book.price.desc()).all()
    print("\nBooks sorted by price (descending):")
    for book in books_sorted:
        print(f"  ${book.price} - {book.title}")

    # Filter with multiple conditions
    from sqlalchemy import and_, or_

    specific_books = session.query(Book).filter(
        and_(Book.price > 25, Book.price < 50)
    ).all()
    print("\nBooks between $25 and $50:")
    for book in specific_books:
        print(f"  {book.title} - ${book.price}")

    # Aggregate functions
    from sqlalchemy import func

    avg_price = session.query(func.avg(Book.price)).scalar()
    print(f"\nAverage book price: ${avg_price:.2f}")

    max_price = session.query(func.max(Book.price)).scalar()
    print(f"Most expensive book: ${max_price}")

    session.close()


if __name__ == "__main__":
    print("=== SQLAlchemy ORM Examples ===\n")

    print("1. SQLAlchemy with SQLite:")
    connect_sqlalchemy_sqlite()

    print("\n2. Advanced Queries:")
    sqlalchemy_advanced_queries()

    print("\n3. SQLAlchemy with PostgreSQL:")
    connect_sqlalchemy_postgresql()

    print("\n4. SQLAlchemy with MySQL:")
    connect_sqlalchemy_mysql()

    print("\n✓ SQLAlchemy examples completed!")
