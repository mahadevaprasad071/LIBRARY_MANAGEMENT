import csv
import os

FILE_NAME = "books.csv"


def create_file():
    """Create books.csv if it doesn't exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Book ID", "Title", "Author", "Status"])


def read_books():
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        return list(reader)


def write_books(rows):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(rows)


def add_book():
    print("\n===== ADD BOOK =====")

    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    rows = read_books()

    for row in rows[1:]:
        if row[0] == book_id:
            print("Book ID already exists!")
            return

    rows.append([book_id, title, author, "Available"])
    write_books(rows)

    print("Book Added Successfully!")


def view_books():
    print("\n===== BOOK LIST =====")

    rows = read_books()

    if len(rows) == 1:
        print("No books available.")
        return

    print("-" * 70)
    print(f"{'ID':<10}{'TITLE':<25}{'AUTHOR':<20}{'STATUS'}")
    print("-" * 70)

    for row in rows[1:]:
        print(f"{row[0]:<10}{row[1]:<25}{row[2]:<20}{row[3]}")

    print("-" * 70)


def search_book():
    print("\n===== SEARCH BOOK =====")

    book_id = input("Enter Book ID: ")

    rows = read_books()

    for row in rows[1:]:
        if row[0] == book_id:
            print("\nBook Found")
            print("Book ID :", row[0])
            print("Title   :", row[1])
            print("Author  :", row[2])
            print("Status  :", row[3])
            return

    print("Book Not Found.")
    
    
def update_book():
    print("\n===== UPDATE BOOK =====")

    book_id = input("Enter Book ID: ")

    rows = read_books()
    found = False

    for i in range(1, len(rows)):
        if rows[i][0] == book_id:
            print("\nCurrent Details")
            print("Title :", rows[i][1])
            print("Author:", rows[i][2])

            rows[i][1] = input("Enter New Title : ")
            rows[i][2] = input("Enter New Author: ")

            found = True
            break

    if found:
        write_books(rows)
        print("Book Updated Successfully!")
    else:
        print("Book Not Found.")


def delete_book():
    print("\n===== DELETE BOOK =====")

    book_id = input("Enter Book ID: ")

    rows = read_books()

    new_rows = [rows[0]]
    deleted = False

    for row in rows[1:]:
        if row[0] == book_id:
            deleted = True
        else:
            new_rows.append(row)

    if deleted:
        write_books(new_rows)
        print("Book Deleted Successfully!")
    else:
        print("Book Not Found.")


def issue_book():
    print("\n===== ISSUE BOOK =====")

    book_id = input("Enter Book ID: ")

    rows = read_books()

    found = False

    for row in rows[1:]:
        if row[0] == book_id:
            found = True

            if row[3] == "Available":
                row[3] = "Issued"
                write_books(rows)
                print("Book Issued Successfully!")
            else:
                print("Book is Already Issued.")

            return

    if not found:
        print("Book Not Found.")


def return_book():
    print("\n===== RETURN BOOK =====")

    book_id = input("Enter Book ID: ")

    rows = read_books()

    found = False

    for row in rows[1:]:
        if row[0] == book_id:
            found = True

            if row[3] == "Issued":
                row[3] = "Available"
                write_books(rows)
                print("Book Returned Successfully!")
            else:
                print("Book is Already Available.")

            return

    if not found:
        print("Book Not Found.")
        
        
def menu():
    
    create_file()

    while True:
        print("\n")
        print("=" * 40)
        print("     LIBRARY MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Issue Book")
        print("7. Return Book")
        print("8. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            update_book()

        elif choice == "5":
            delete_book()

        elif choice == "6":
            issue_book()

        elif choice == "7":
            return_book()

        elif choice == "8":
            print("\nThank you for using Library Management System!")
            print("Goodbye 👋")
            break

        else:
            print("Invalid Choice! Please try again.")


if __name__ == "__main__":
    menu()
    