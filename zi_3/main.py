from bon_de_ordine import Ordine
import pickle
with open("library.pkl", "rb") as f_r:
    jurnal = pickle.load(f_r)

jurnal.show_tasks()

while True:
    is_continue = input("Continue? y/n")
    if is_continue == 'n':
        break
    new_task = input("Enter a task please : ")
    jurnal.add_task(new_task)


jurnal.show_tasks()