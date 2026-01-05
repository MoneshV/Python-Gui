#  grid () - manger that organise widgets in a table - like structure  in a parent widget.

from tkinter import *

root = Tk()

frame = Frame(root, bg = 'pink', relief = 'sunken', bd = 5)
frame.pack()

Label(frame, text = 'Enter your info', font =('arial',20)).grid(row = 0, column = 1, columnspan = 2)

firstname = Label(frame, text = 'First name ', width = 20).grid()
firstname = Entry(frame).grid(row = 1, column = 1)


lastname = Label(frame, text = 'Last name ').grid()
lastname = Entry(frame).grid(row = 2, column = 1)


email = Label(frame, text = 'Email').grid()
email = Entry(frame).grid(row = 3, column = 1)

Button(frame,text = 'Submit').grid(row = 4, column = 1, columnspan = 2)

root.mainloop()