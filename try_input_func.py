def try_input(the_class, text : str = ""):
    while True:
        try:
            the_var = the_class(input(text))
        except:
            print(f"Wrong data introduced")
        else:
            break
    
    return the_var

def condition(strings):
    if strings != 'Y' and strings != 'N':
        return False
    return True

