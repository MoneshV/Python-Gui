from tkinter import *

def back():
    entry.delete(len(entry.get())-1,END)
    entry.config(state = 'normal')

def delete():
    entry.delete(0,END)
    entry.config(state = 'readonly')

def submit():
    username = entry.get()
    print(f'Username is {username}')
    entry.config(state ='disable')


root = Tk()
entry = Entry(root,font=('arial',20),fg = '#00FF00',bg = 'black',show ='*')
entry.pack(side = 'left')

backspace_button = Button(root,text = 'Backspace', command = back)
backspace_button.pack(side ='right')


delete_button = Button(root,text = 'Delete',command = delete)
delete_button.pack(side = 'right')

submit_button = Button(root,text = 'Submit',command = submit)
submit_button.pack(side = 'right')
root.mainloop()