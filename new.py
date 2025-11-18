from tkinter import *
import tkinter.font as tkF


def get_value():
    print(spn_var.get())

root = Tk()

x=10
spn_var = IntVar(value=x)

myFont = tkF.Font(family="Arial", size=28, weight=tkF.NORMAL)

spn = Spinbox(from_=0, to=100, font=myFont, textvariable=spn_var)

btn = Button(text="print", command=get_value, font=myFont)
spn.grid(row=0, column=0)
btn.grid(row=1, column=0)
root.mainloop()
