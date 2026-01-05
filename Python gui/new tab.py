from tkinter import *
from tkinter import ttk

root = Tk()

notebook = ttk.Notebook(root)

tab1 = Frame(notebook)
tab2 = Frame(notebook)

notebook.add(tab1, text = 'Tab1')
notebook.add(tab2, text = 'Tab2')

notebook.pack(expand = True, fill = 'both')  # expand  = it expand fill any space otherwise it used. // fill = fill in default it set x or y axis. 

Label(tab1, text = 'This is a tab1 ', width = 50, height = 25).pack()
Label(tab2, text = 'This is a tab2 ', width = 50, height = 25).pack()

root.mainloop()