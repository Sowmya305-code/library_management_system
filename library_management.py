import json
import os
from datetime import datetime, timedelta


class LibraryManagementSystem:
    def __init__(self):
        self.books_file = "books.json"
        self.members_file = "members.json"
        self.issues_file = "issues.json"

        self.books = self.load_data(self.books_file)
        self.members = self.load_data(self.members_file)
        self.issues = self.load_data(self.issues_file)

    # ---------------- DATA STORAGE ----------------

    def load_data(self, filename):
        try:
            if os.path.exists(filename):
                with open(filename, "r") as file:
                    return json.load(file)
            return []
        except (json.JSONDecodeError, OSError):
            return []

    def save_data(self, filename, data):
        try:
            with open(filename, "w") as file:
                json.dump(data, file, indent=4)
        except OSError as e:
            print("Error saving data:", e)

    def save_all(self):
        self.save_data(self.books_file, self.books)
        self.save_data(self.members_file, self.members)
        self.save_data(self.issues_file, self.issues)

    # ---------------- BOOK MANAGEMENT ----------------

    def add_book(self):
        print("\n--- Add Book ---")

        book_id = input("Enter Book ID: ").strip()

        if any(book["id"] == book_id for book in self.books):
            print("Book ID already exists.")
            return

        title = input("Enter Book Title: ").strip()
        author = input("Enter Author: ").strip()
        category = input("Enter Category: ").strip()

        if not title or not author or not category:
            print("All fields are required.")
            return

        book = {
            "id": book_id,
            "title": title,
            "author": author,
            "category": category,
            "available": True
        }

        self.books.append(book)
        self.save_data(self.books_file, self.books)

        print("Book added successfully.")

    def view_books(self):
        print("\n--- All Books ---")

        if not self.books:
            print("No books available.")
            return

        print("-" * 80)
        print(f"{'ID':<10}{'Title':<25}{'Author':<20}{'Category':<15}{'Status':<10}")
        print("-" * 80)

        for book in self.books:
            status = "Available" if book["available"] else "Issued"

            print(
                f"{book['id']:<10}"
                f"{book['title'][:23]:<25}"
                f"{book['author'][:18]:<20}"
                f"{book['category'][:13]:<15}"
                f"{status:<10}"
            )

        print("-" * 80)

    def search_books(self):
        print("\n--- Search Books ---")

        keyword = input("Enter title, author, category, or ID: ").strip().lower()

        if not keyword:
            print("Please enter a search keyword.")
            return

        results = []

        for book in self.books:
            if (
                keyword in book["id"].lower()
                or keyword in book["title"].lower()
                or keyword in book["author"].lower()
                or keyword in book["category"].lower()
            ):
                results.append(book)

        if not results:
            print("No matching books found.")
            return

        print("\nSearch Results:")
        for book in results:
            status = "Available" if book["available"] else "Issued"

            print(
                f"ID: {book['id']} | "
                f"Title: {book['title']} | "
                f"Author: {book['author']} | "
                f"Category: {book['category']} | "
                f"Status: {status}"
            )

    def delete_book(self):
        print("\n--- Delete Book ---")

        book_id = input("Enter Book ID: ").strip()

        book = next((b for b in self.books if b["id"] == book_id), None)

        if book is None:
            print("Book not found.")
            return

        if not book["available"]:
            print("Cannot delete an issued book.")
            return

        self.books.remove(book)
        self.save_data(self.books_file, self.books)

        print("Book deleted successfully.")

    # ---------------- MEMBER MANAGEMENT ----------------

    def add_member(self):
        print("\n--- Add Member ---")

        member_id = input("Enter Member ID: ").strip()

        if any(member["id"] == member_id for member in self.members):
            print("Member ID already exists.")
            return

        name = input("Enter Member Name: ").strip()
        phone = input("Enter Phone Number: ").strip()
        email = input("Enter Email: ").strip()

        if not name or not phone or not email:
            print("All fields are required.")
            return

        member = {
            "id": member_id,
            "name": name,
            "phone": phone,
            "email": email
        }

        self.members.append(member)
        self.save_data(self.members_file, self.members)

        print("Member added successfully.")

    def view_members(self):
        print("\n--- All Members ---")

        if not self.members:
            print("No members available.")
            return

        print("-" * 75)
        print(f"{'ID':<12}{'Name':<25}{'Phone':<18}{'Email':<25}")
        print("-" * 75)

        for member in self.members:
            print(
                f"{member['id']:<12}"
                f"{member['name'][:23]:<25}"
                f"{member['phone'][:16]:<18}"
                f"{member['email'][:23]:<25}"
            )

        print("-" * 75)

    def search_members(self):
        print("\n--- Search Members ---")

        keyword = input("Enter member ID, name, phone, or email: ").strip().lower()

        if not keyword:
            print("Please enter a search keyword.")
            return

        results = []

        for member in self.members:
            if (
                keyword in member["id"].lower()
                or keyword in member["name"].lower()
                or keyword in member["phone"].lower()
                or keyword in member["email"].lower()
            ):
                results.append(member)

        if not results:
            print("No matching members found.")
            return

        for member in results:
            print(
                f"ID: {member['id']} | "
                f"Name: {member['name']} | "
                f"Phone: {member['phone']} | "
                f"Email: {member['email']}"
            )

    def delete_member(self):
        print("\n--- Delete Member ---")

        member_id = input("Enter Member ID: ").strip()

        member = next(
            (m for m in self.members if m["id"] == member_id),
            None
        )

        if member is None:
            print("Member not found.")
            return

        active_issue = any(
            issue["member_id"] == member_id and issue["status"] == "Issued"
            for issue in self.issues
        )

        if active_issue:
            print("Cannot delete member because they have an issued book.")
            return

        self.members.remove(member)
        self.save_data(self.members_file, self.members)

        print("Member deleted successfully.")

    # ---------------- ISSUE BOOK ----------------

    def issue_book(self):
        print("\n--- Issue Book ---")

        book_id = input("Enter Book ID: ").strip()
        member_id = input("Enter Member ID: ").strip()

        book = next((b for b in self.books if b["id"] == book_id), None)
        member = next((m for m in self.members if m["id"] == member_id), None)

        if book is None:
            print("Book not found.")
            return

        if member is None:
            print("Member not found.")
            return

        if not book["available"]:
            print("Book is already issued.")
            return

        # Maximum 3 books per member
        issued_count = sum(
            1
            for issue in self.issues
            if issue["member_id"] == member_id
            and issue["status"] == "Issued"
        )

        if issued_count >= 3:
            print("Member cannot issue more than 3 books.")
            return

        issue_date = datetime.now().strftime("%Y-%m-%d")
        due_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")

        issue_record = {
            "book_id": book_id,
            "member_id": member_id,
            "issue_date": issue_date,
            "due_date": due_date,
            "return_date": "",
            "status": "Issued"
        }

        self.issues.append(issue_record)
        book["available"] = False

        self.save_all()

        print("Book issued successfully.")
        print("Issue Date:", issue_date)
        print("Due Date:", due_date)

    # ---------------- RETURN BOOK ----------------

    def return_book(self):
        print("\n--- Return Book ---")

        book_id = input("Enter Book ID: ").strip()

        issue = next(
            (
                i for i in self.issues
                if i["book_id"] == book_id
                and i["status"] == "Issued"
            ),
            None
        )

        if issue is None:
            print("This book is not currently issued.")
            return

        issue["return_date"] = datetime.now().strftime("%Y-%m-%d")
        issue["status"] = "Returned"

        book = next(
            (b for b in self.books if b["id"] == book_id),
            None
        )

        if book:
            book["available"] = True

        self.save_all()

        print("Book returned successfully.")

    # ---------------- ISSUE RECORDS ----------------

    def view_issues(self):
        print("\n--- Issue & Return Records ---")

        if not self.issues:
            print("No issue records found.")
            return

        for issue in self.issues:
            print(
                f"Book ID: {issue['book_id']} | "
                f"Member ID: {issue['member_id']} | "
                f"Issue Date: {issue['issue_date']} | "
                f"Due Date: {issue['due_date']} | "
                f"Return Date: {issue['return_date'] or 'Not Returned'} | "
                f"Status: {issue['status']}"
            )

    # ---------------- FILTER ----------------

    def filter_books(self):
        print("\n--- Filter Books ---")

        category = input("Enter category: ").strip().lower()

        if not category:
            print("Category cannot be empty.")
            return

        results = [
            book for book in self.books
            if category in book["category"].lower()
        ]

        if not results:
            print("No books found in this category.")
            return

        for book in results:
            status = "Available" if book["available"] else "Issued"

            print(
                f"ID: {book['id']} | "
                f"Title: {book['title']} | "
                f"Author: {book['author']} | "
                f"Category: {book['category']} | "
                f"Status: {status}"
            )

    # ---------------- MAIN MENU ----------------

    def menu(self):
        while True:
            print("\n" + "=" * 50)
            print("       LIBRARY MANAGEMENT SYSTEM")
            print("=" * 50)

            print("1. Add Book")
            print("2. View Books")
            print("3. Search Books")
            print("4. Filter Books")
            print("5. Delete Book")
            print("6. Add Member")
            print("7. View Members")
            print("8. Search Members")
            print("9. Delete Member")
            print("10. Issue Book")
            print("11. Return Book")
            print("12. View Issue Records")
            print("13. Exit")

            print("=" * 50)

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.add_book()

                elif choice == "2":
                    self.view_books()

                elif choice == "3":
                    self.search_books()

                elif choice == "4":
                    self.filter_books()

                elif choice == "5":
                    self.delete_book()

                elif choice == "6":
                    self.add_member()

                elif choice == "7":
                    self.view_members()

                elif choice == "8":
                    self.search_members()

                elif choice == "9":
                    self.delete_member()

                elif choice == "10":
                    self.issue_book()

                elif choice == "11":
                    self.return_book()

                elif choice == "12":
                    self.view_issues()

                elif choice == "13":
                    self.save_all()
                    print("Thank you for using Library Management System.")
                    break

                else:
                    print("Invalid choice. Please enter a number from 1 to 13.")

            except Exception as e:
                print("An unexpected error occurred:", e)


# ---------------- RUN PROGRAM ----------------

if __name__ == "__main__":
    library = LibraryManagementSystem()
    library.menu()