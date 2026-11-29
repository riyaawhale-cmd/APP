class Book:
    def __init__(self,book_id,title):
        self.book_id = book_id
        self.title = title
        self.available = True

class Patron:
    def __init__(self,patron_id,name):
        self.patron_id = patron_id
        self.name = name

class library:
    def __init__(self):
        self.books = []
        self.patrons = []

    def add_book(self,book):
        self.books.append(book)
        print("Book added successfully!")

    def register_patron(self,patron):
        self.patrons.append(patron)
        print("Patron registred successfully!")

    def borrow_book(self,book_id):
        for book in self.books:
            if book.book_id == book_id:
                book.available = True
                print("Bok borrowed successfully!")
                return
            print("Book not available!")

    def return_book(self,book_id):
        for book in self.books:
            if book.book_id == book_id:
                book.available = True
                print("Book returend available!")
                return
            print("Book not found!")

#Main Program

library = library()

b1 = Book(101,"Python Programming")
b2 = Book(102,"Java Programming")

p1 = Patron(1,"Riya")

library.add_book(b1)
library.add_book(b2)

library.register_patron(p1)

library.borrow_book(101)
library.return_book(101)

