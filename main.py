# доделать интерфейс и баловаться с кнопками
from tkinter import *
import tkinter.font as tkF

def clicked():
    if checked.get():
        print('файл удален, действие необратимо!')

root = Tk()
root.title("Список покупок")
myFont = tkF.Font(family="Arial", size=28, weight=tkF.NORMAL)
myFont_small = tkF.Font(family="Arial", size=18, weight=tkF.NORMAL)

btn = Button(text="УДОЛИ!!!", font=myFont, command=clicked)
checked = BooleanVar()
chbx = Checkbutton(font=myFont, variable=checked, text='МОЖНО')

btn.grid(row=0, column=0)
chbx.grid(row=1, column=0)

root.mainloop()
