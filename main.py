from members import add_member, list_members, update_member_email, delete_member
from books import add_book, list_books, search_books, update_book_stock, delete_book
from transactions import borrow_book, return_book
from reports import top_borrowed_books, overdue_members, total_borrowed_per_member
def main_menu():
    print("\n=== Library Management System ===")
    print("1. Manage Members")
    print("2. Manage Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Reports")
    print("6. Exit")
    choice = input("Select an option: ")
    return choice
def members_menu():
    while True:
        print("\n--- Members Menu ---")
        print("1. Add Member")
        print("2. List Members")
        print("3. Update Member Email")
        print("4. Delete Member")
        print("5. Back")
        choice = input("Select: ")
        if choice == "1":
            name = input("Enter member name: ")
            email = input("Enter member email: ")
            print(add_member(name, email))
        elif choice == "2":
            members = list_members()
            for m in members:
                print(m)
        elif choice == "3":
            member_id = int(input("Member ID to update: "))
            new_email = input("New email: ")
            print(update_member_email(member_id, new_email))
        elif choice == "4":
            member_id = int(input("Member ID to delete: "))
            print(delete_member(member_id))
        elif choice == "5":
            break
        else:
            print("Invalid option!")
def books_menu():
    while True:
        print("\n--- Books Menu ---")
        print("1. Add Book")
        print("2. List All Books")
        print("3. Search Books")
        print("4. Update Book Stock")
        print("5. Delete Book")
        print("6. Back")
        choice = input("Select: ")
        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            category = input("Category: ")
            stock = int(input("Stock: "))
            print(add_book(title, author, category, stock))
        elif choice == "2":
            books = list_books()
            for b in books:
                print(b)
        elif choice == "3":
            keyword = input("Enter keyword to search: ")
            results = search_books(keyword)
            for b in results:
                print(b)
        elif choice == "4":
            book_id = int(input("Book ID to update: "))
            stock = int(input("New Stock: "))
            print(update_book_stock(book_id, stock))
        elif choice == "5":
            book_id = int(input("Book ID to delete: "))
            print(delete_book(book_id))
        elif choice == "6":
            break
        else:
            print("Invalid option!")
def borrow_menu():
    member_id = int(input("Member ID: "))
    book_id = int(input("Book ID: "))
    print(borrow_book(member_id, book_id))
def return_menu():
    member_id = int(input("Member ID: "))
    book_id = int(input("Book ID: "))
    print(return_book(member_id, book_id))
def reports_menu():
    while True:
        print("\n--- Reports Menu ---")
        print("1. Top 5 Most Borrowed Books")
        print("2. Members with Overdue Books (>14 days)")
        print("3. Total Books Borrowed per Member")
        print("4. Back")
        choice = input("Select: ")
        if choice == "1":
            top = top_borrowed_books()
            print("Book ID | Borrow Count")
            for book_id, count in top:
                print(f"{book_id} | {count}")
        elif choice == "2":
            overdue = overdue_members()
            for r in overdue:
                print(r)
        elif choice == "3":
            totals = total_borrowed_per_member()
            for member_id, count in totals.items():
                print(f"Member {member_id}: {count} books")
        elif choice == "4":
            break
        else:
            print("Invalid option!")
if __name__ == "__main__":
    while True:
        choice = main_menu()
        if choice == "1":
            members_menu()
        elif choice == "2":
            books_menu()
        elif choice == "3":
            borrow_menu()
        elif choice == "4":
            return_menu()
        elif choice == "5":
            reports_menu()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option!")
