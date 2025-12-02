from tkinter import Button, Label, Tk, Entry, Listbox
import tkinter.font as tkF


def add_name():
    name = name_entry.get()
    if name:
        names_lst.insert(0, name)


def add_nik():
    nik = nik_entry.get()
    if nik:
        nik_lst.insert(0, nik)


def remove_name():
    index = names_lst.curselection()
    if index:
        names_lst.delete(index)


def remove_nik():
    index = nik_lst.curselection()
    if index:
        nik_lst.delete(index)


def generate_name():
    pass


root = Tk()
my_font = tkF.Font(family="Arial", size=28, weight=tkF.NORMAL)
p = {"padx": 5, "pady": 5}

# элементы
add_name_btn = Button(text='Добавить имя', command=add_name)
add_nik_btn = Button(text='Добавить прозвище', command=add_nik)
gen_character_btn = Button(text='Генерировать имя персонажа')
remove_name_btn = Button(text='Удалить имя', command=remove_name)
remove_nik_btn = Button(text='Удалить прозвище', command=remove_nik)
names_lst = Listbox()
nik_lst = Listbox()
name_lbl = Label(text='Имя персонажа: ')
name_entry = Entry()
nik_entry = Entry()
# размещение
root.columnconfigure(0, weight=3)
root.columnconfigure(1, weight=1)
root.columnconfigure(2, weight=3)
root.columnconfigure(3, weight=1)

name_entry.grid(row=0, column=0)
add_name_btn.grid(row=0, column=1)
nik_entry.grid(row=0, column=2)
add_nik_btn.grid(row=0, column=3)
names_lst.grid(row=1, column=0, columnspan=2)
nik_lst.grid(row=1, column=2, columnspan=2)
remove_name_btn.grid(row=2, column=0, columnspan=2)
remove_nik_btn.grid(row=2, column=2, columnspan=2)
gen_character_btn.grid(row=3, column=0, columnspan=4)
name_lbl.grid(row=4, column=0)

root.mainloop()
