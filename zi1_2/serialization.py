from book_class import Book
import json

list_of_books = [
    Book("PRima", "JK Rowling", 200, "Utopia"),
    Book("tri", "kalvin", 232232, "Comic book"),
    Book("Cilisa", "232", 1000, "Philosophy")
]

dict_data = {}
for i , j in enumerate(list_of_books):
    dict_data[i] = [j.title, j.author, j.published, j.genre]

with open("data.json" , "w") as f_w:
    json.dump(dict_data, f_w)
