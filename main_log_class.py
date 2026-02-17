from log_class import Log
from try_input_func import try_input, condition

the_logs_list = []



command = input("Do you want to introduce new logs? (Y/N)")
while not condition(command):
    command = input("Wrong input, plase enter : Y/N ")

while command == 'Y':
    creation_time = try_input(the_class = str, text = "Enter the Creation time please : ")
    max_temp = try_input(the_class=float, text="Exter the maximum temperature")
    min_temp = try_input(the_class=float, text="Exter the minimum temperature")

    log = Log(creation_time, max_temp, min_temp)
    the_logs_list.append(log)
    command = input(f"Do you want to introduce a new one? (Y/N)")


for log in the_logs_list:
    print(log)