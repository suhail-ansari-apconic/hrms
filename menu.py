def get_choice(list_options):
    for option in list_options:
        print(1 + list_options.index(option), ": ", option, sep="")
    choice = int(input("Enter your choice: "))
    return choice