from data import books, issued_books
def issue_book():
    book_name = input("Enter the name of the book 📔 to issue: ")
    if book_name in books:
        books.remove(book_name)
        issued_books.append(book_name)
        print(f"{book_name} has been issued.")
        print(f"Books currently remaining are: {books}")
    else:
        print(f"{book_name} is not available in the library.😔")