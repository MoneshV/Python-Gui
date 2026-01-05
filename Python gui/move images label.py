from tkinter import *

def move_up(event):

    label.place(x = label.winfo_x() , y = label.winfo_y() - 10)

def move_down(event):

    label.place(x = label.winfo_x() , y = label.winfo_y() + 10)

def move_left(event):

    label.place(x = label.winfo_x() - 10 , y = label.winfo_y())

def move_right(event):

    label.place(x = label.winfo_x() + 10 , y = label.winfo_y())



root = Tk()

car = PhotoImage(file = 'D:\\Python gui\\Car48.png')

root.bind('<w>', move_up)
root.bind('<s>', move_down)
root.bind('<a>', move_left)
root.bind('<d>', move_right)

root.bind('<Up>', move_up)
root.bind('<Down>', move_down)
root.bind('<Left>', move_left)
root.bind('<Right>', move_right)

label = Label(root, image = car)
label.place(x= 0, y = 0)

root.mainloop()