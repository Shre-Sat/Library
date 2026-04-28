from data import books
def add_book():
    while True:
        book_name = input("Enter the name of the book: ")
        books.append(book_name)
        print(f"{book_name} has been added to the library.")
        continue_adding = input("Do you want to add another book? (yes/no): ")
        if continue_adding.lower() != "yes":
            break
