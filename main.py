from addbooks import add_book
from showbooks import show_books
from issuebooks import issue_book
from removebooks import return_book
def library():
    while True:
      print("\n1. add book")
      print("\n2. show book")
      print("\n3. issue books")
      print("\n4. return books")
      print("\n5. exit")
      choice = input("enter your choice :" )
      if choice.isdigit():
         choice = int(choice)
         if choice == 1: add_book()
         elif choice == 2: show_books()
         elif choice ==3 : issue_book()
         elif choice ==4:  return_book()
         elif choice == 5:
            print("thankyou")
            break
         else: print("invalid choice")
      else: 
         print("invalid input")  
#function calling
library()         