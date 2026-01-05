from tkinter import *
from tkinter import colorchooser

def click():
    # color = colorchooser.askcolor()
    # print(color)
    # colhex = color[1]
    # print(colhex)
    # root.config(bg = colhex)

    root.config(bg = colorchooser.askcolor()[1])

root = Tk()
root.geometry("420x420")

button = Button(root,text = 'BG COLOR',command = click)
button.pack()
root.mainloop()