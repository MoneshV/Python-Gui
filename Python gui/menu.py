from tkinter import *

def Open():
    print('You opened file')


def save():
    print('you saved a file')



root = Tk()

menubar = Menu(root)
root.config(menu = menubar)

openimage = PhotoImage(file = 'D:\\python gui\\open48.png')
saveimage = PhotoImage(file = 'D:\\python gui\\save48.png')
exitimage = PhotoImage(file = 'D:\\python gui\\close48.png')

file_menu = Menu(menubar, tearoff = 0)
menubar.add_cascade(label = 'File',menu = file_menu)
file_menu.add_command(label ='open', command = Open, image = openimage, compound = 'left')
file_menu.add_command(label ='save',command = save, image = saveimage, compound = 'left')
file_menu.add_separator()
file_menu.add_command(label ='exit',command = quit, image = exitimage, compound = 'left')

edit_menu = Menu(menubar,tearoff = 0)
menubar.add_cascade(label='Edit', menu = edit_menu)
edit_menu.add_command(label ='Cut')
edit_menu.add_command(label ='Copy')
edit_menu.add_command(label ='Paste')


root.mainloop()