from data import books
def show_books():
    if not books:
        print("No books in the library.😭")
    else:
        print("Books available in the library:")
        for book in books:
            print(book)