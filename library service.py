from exceptions import BookNotFoundError

class LibraryService:

def init (self):

self. books

def add_book(self, book):

self. books[book.book_id]

book

def borrow book(self, book_id):

book self. books.get(book_id)

if book is None:

raise BookNotFoundError("Book not found.")

return "You borrowed (book.title)