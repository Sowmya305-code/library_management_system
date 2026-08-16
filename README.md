# Library Management System

A comprehensive Python-based library management system for managing books, members, and book issues in a library.

## Features

- **Book Management**: Add, remove, and track books with ISBN and author information
- **Member Management**: Register and remove library members with contact details
- **Issue Tracking**: Issue books to members and track return dates
- **Inventory Management**: Automatically update available book copies
- **Issue History**: Maintain complete history of all book issues and returns
- **Query Functions**: View book info, member details, and issued books

## Project Structure

```
library-management-system/
├── library_management.py    # Main application file
├── books.json              # Books database
├── members.json            # Members database
├── issues.json             # Issues/borrowing history
└── README.md              # This file
```

## Data Files

### books.json
Stores information about all books in the library:
```json
{
  "B001": {
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "978-0743273565",
    "total_copies": 3,
    "available_copies": 3,
    "added_date": "2026-08-16T00:00:00"
  }
}
```

### members.json
Stores information about library members:
```json
{
  "M001": {
    "name": "John Smith",
    "email": "john.smith@email.com",
    "phone": "+1-555-0101",
    "registration_date": "2026-08-15T10:30:00",
    "books_issued": 1
  }
}
```

### issues.json
Stores all book issue and return records:
```json
[
  {
    "issue_id": "B001_M001_1723843200",
    "book_id": "B001",
    "member_id": "M001",
    "issue_date": "2026-08-16T10:00:00",
    "due_date": "2026-08-30T10:00:00",
    "return_date": null
  }
]
```

## Usage

### Running the Application

```bash
python library_management.py
```

This launches an interactive menu-driven interface.

### Menu Options

1. **Add Book**: Add a new book to the library
2. **Remove Book**: Remove a book from the system (only if all copies are available)
3. **Register Member**: Register a new library member
4. **Remove Member**: Remove a member (only if they have no issued books)
5. **Issue Book**: Issue a book to a member
6. **Return Book**: Record the return of an issued book
7. **View Book Info**: Display details of a specific book
8. **View Member Info**: Display details of a specific member with their issued books
9. **List All Books**: Display all books in the library with availability
10. **List All Members**: Display all registered members
11. **List All Issues**: Display all issue and return records
12. **Exit**: Close the application

### Example Workflow

```
1. Add a book (Book ID: B001, Title: The Great Gatsby)
2. Register a member (Member ID: M001, Name: John Smith)
3. Issue a book to the member
4. View member's issued books
5. Return the book when member returns it
```

## Class and Method Reference

### LibraryManagementSystem

Main class handling all library operations.

#### Methods

- `add_book(book_id, title, author, isbn, copies)`: Add a new book
- `remove_book(book_id)`: Remove a book
- `register_member(member_id, name, email, phone)`: Register a new member
- `remove_member(member_id)`: Remove a member
- `issue_book(book_id, member_id, issue_days)`: Issue a book to a member
- `return_book(issue_id)`: Record book return
- `get_book_info(book_id)`: Get book details
- `get_member_info(member_id)`: Get member details
- `get_member_issued_books(member_id)`: Get books currently issued to a member
- `list_all_books()`: Display all books
- `list_all_members()`: Display all members
- `list_all_issues()`: Display all issue records

## Sample Data

The system comes with pre-populated sample data:

### Books
- The Great Gatsby (3 copies)
- To Kill a Mockingbird (2 copies)
- 1984 (4 copies)
- Pride and Prejudice (2 copies)
- The Catcher in the Rye (1 copy)

### Members
- John Smith
- Sarah Johnson
- Michael Brown
- Emily Davis
- David Wilson

## Features in Detail

### Book Management
- Track total and available copies
- Automatic inventory updates when issuing/returning
- Prevent removal of books with issued copies
- ISBN and author tracking

### Member Management
- Contact information storage
- Books issued counter
- Registration date tracking
- Prevention of removing members with outstanding issues

### Issue Tracking
- Automatic issue date and due date calculation
- Unique issue IDs for tracking
- Return date recording
- Support for customizable issue periods (default 14 days)

### Data Persistence
- All data automatically saved to JSON files
- Persistent storage across sessions
- Easy backup and migration

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Error Handling

The system provides:
- Duplicate ID prevention
- Existence checking before operations
- Inventory validation
- Member activity validation
- User-friendly error messages

## Future Enhancements

Potential improvements could include:
- Fine calculation for overdue books
- Book search and filtering
- Member activity history
- Database migration (SQLite/PostgreSQL)
- Web interface
- Email notifications for due dates
- Advanced reporting

## License

This project is open source and available for educational use.

## Author

Library Management System v1.0

## Support

For issues or feature requests, please refer to the documentation or review the code comments for detailed implementation information.
