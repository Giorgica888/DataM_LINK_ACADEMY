from book_class import Book
import json
from pprint import pprint
dict_data = {}
my_favorite_books_list = []

with open("data.json" , "r") as f_r:
    dict_data = json.loads(f_r.read())

for i in dict_data.keys():
    my_favorite_books_list.append(dict_data[i])


pprint(my_favorite_books_list)
