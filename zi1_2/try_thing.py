import os

import pickle

from Book import Book

 

books = []

 

if os.path.exists('library.pkl'):

    with open('library.pkl', 'rb') as file:

        books = pickle.load(file)

old_books = books[:]
for book in old_books:
    print(book)
 

command = input("Add new (Y/N)?")

 

while command == 'Y':

 

    book_title = input("Book title:")

    book_author = input("Book author:")

    book_published = input("Year of publishing:")

    book_published = int(book_published)

    book_genre = input("Book genre:")

 

    book = Book(book_title, book_author, book_published, book_genre)

 

    books.append(book)

    with open('library.pkl', 'wb') as file:

        pickle.dump(books, file)

 

    print(f"You have added new book : {book.title}")

 

    command = input("Add new (Y/N)?")

 

print("\nAll books in the library:")

for book in books:

    print(book)
print("\nGoodbye!")