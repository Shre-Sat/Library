from data import books, issued_books
def return_book():
    book_name = input("Enter the name of the book 📔 to return: ")
    if book_name in issued_books:
        issued_books.remove(book_name)
        books.append(book_name)
        print(f"{book_name} has been returned. Thank you!😊")
    else:
        print(f"{book_name} was not issued from this library.😔")   