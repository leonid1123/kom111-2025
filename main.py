# доделать интерфейс и баловаться с кнопками
from tkinter import *
import tkinter.font as tkF

def clear_list():
    lst.delete(0,lst.size())
    if len(prices)>0:
        prices.clear()

def add_item():
    user_text = user_input.get()
    user_price = user_input_price.get()
    prices.append(int(user_price))
    total_price = sum(prices)
    print(total_price)
    lines = lst.size()
    lst.insert(lines+1,user_text+" "+user_price)
    user_input.delete(0,100)
    user_input_price.delete(0,100)

root = Tk()
root.title("Список покупок")
prices = []
myFont = tkF.Font(family="Arial", size=28, weight=tkF.NORMAL)
myFont_small = tkF.Font(family="Arial", size=18, weight=tkF.NORMAL)

lst = Listbox(height=15, 
              width=25,
              font=myFont,
              highlightcolor="#99C1CF")
btn = Button(font=myFont,text='добавить', command=add_item)
del_btn = Button(font=myFont,
                 text='Очистить список', 
                 command=clear_list,
                 bg='red')
user_input = Entry(font=myFont)
user_input_price = Entry(font=myFont)

name_lbl = Label(text='Название',font=myFont_small)
price_lbl = Label(text='Цена', font=myFont_small)
total_price = Label(text='ИТОГО: ')

lst.grid(row=0, column=0, rowspan=14)
btn.grid(row=0,column=1)
name_lbl.grid(row=1, column=1)
user_input.grid(row=2,column=1)
price_lbl.grid(row=3, column=1)
user_input_price.grid(row=4, column=1)
del_btn.grid(row=5,column=1)
total_price.grid(row=15, column=0)

lst.insert(1,'Вторая пара')
lst.insert(2,'Яблоки 8кг.')
lst.insert(3,'тут что-то написано')
root.mainloop()
