notes=[]
def add_note(_note):
    notes.append(_note)

def show_all():
    for item in notes:
        print(item, "\n")

key = True
while key:
    selection = input("1-просмотреть, 2- добавить:  ")
    if selection == "1":
        show_all()
    if selection == "2":
        user_input = input("Введите заметку:  ")
        add_note(user_input)
    choise = input("0-закончить, что угодно - продолжить:  ")
    if choise == "0":
        key = False