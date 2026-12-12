import sqlite3
from datetime import datetime

DB_NAME = "books.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        format TEXT,
        genre TEXT,
        status TEXT DEFAULT 'Not Started',
        times_read INTEGER DEFAULT 0,
        hours_read REAL DEFAULT 0,
        rating INTEGER,
        notes TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reading_sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        date_read TEXT,
        hours REAL,
        FOREIGN KEY(book_id) REFERENCES books(id)
    )
    """)

    conn.commit()
    conn.close()


def add_book():
    print("\nADD BOOK")
    print("-" * 30)

    title = input("Title: ")
    author = input("Author: ")
    book_format = input("Format (Hardback/Paperback/eBook): ")
    genre = input("Genre: ")

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO books
    (title, author, format, genre)
    VALUES (?, ?, ?, ?)
    """, (title, author, book_format, genre))

    conn.commit()
    conn.close()

    print("Book added successfully.")


def view_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id,title,author,format,status,times_read,hours_read
    FROM books
    ORDER BY title
    """)

    books = cursor.fetchall()

    print("\nYOUR BOOKS")
    print("-" * 80)

    for book in books:
        print(
            f"ID:{book[0]} | "
            f"{book[1]} | "
            f"{book[2]} | "
            f"{book[3]} | "
            f"Status:{book[4]} | "
            f"Read:{book[5]}x | "
            f"Hours:{book[6]}"
        )

    conn.close()


def mark_finished():

    book_id = input("Book ID: ")

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE books
    SET status='Finished',
        times_read = times_read + 1
    WHERE id=?
    """, (book_id,))

    conn.commit()
    conn.close()

    print("Book marked as finished.")


def log_reading_session():

    book_id = input("Book ID: ")
    hours = float(input("Hours read: "))

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO reading_sessions
    (book_id,date_read,hours)
    VALUES(?,?,?)
    """, (
        book_id,
        datetime.now().strftime("%Y-%m-%d"),
        hours
    ))

    cursor.execute("""
    UPDATE books
    SET hours_read = hours_read + ?
    WHERE id = ?
    """, (hours, book_id))

    conn.commit()
    conn.close()

    print("Reading session logged.")


def search_books():

    search = input("Search title: ")

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM books
    WHERE title LIKE ?
    """, (f"%{search}%",))

    results = cursor.fetchall()

    for book in results:
        print(
            f"{book[0]} | {book[1]} | "
            f"{book[2]} | {book[4]}"
        )

    conn.close()


def statistics():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM books"
    )
    total_books = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM books WHERE status='Finished'"
    )
    finished_books = cursor.fetchone()[0]

    cursor.execute(
        "SELECT SUM(hours_read) FROM books"
    )
    total_hours = cursor.fetchone()[0]

    total_hours = total_hours if total_hours else 0

    print("\nSTATISTICS")
    print("-" * 30)
    print(f"Total Books: {total_books}")
    print(f"Finished Books: {finished_books}")
    print(f"Total Hours Read: {total_hours:.2f}")

    conn.close()


def main():

    create_tables()

    while True:

        print("\n")
        print("=" * 40)
        print("BOOK TRACKER")
        print("=" * 40)

        print("1. Add Book")
        print("2. View Books")
        print("3. Mark Finished")
        print("4. Log Reading Session")
        print("5. Search Books")
        print("6. Statistics")
        print("7. Exit")

        choice = input("Select: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            mark_finished()

        elif choice == "4":
            log_reading_session()

        elif choice == "5":
            search_books()

        elif choice == "6":
            statistics()

        elif choice == "7":
            print("Goodbye")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()