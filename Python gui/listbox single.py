from tkinter import *

def submit():
    print('you ordered :')
    print(listbox.get(listbox.curselection()))

def add():
    listbox.insert(listbox.size(), entry.get())
    listbox.config(height = listbox.size())

def delete():
    listbox.delete(listbox.curselection())
    listbox.config(height = listbox.size())

root = Tk()
listbox = Listbox(root, bg = '#f7ffde', font =('constantia',15), width = 15)
listbox.pack()

listbox.insert(1,'pizza')
listbox.insert(2,'burger')
listbox.insert(3,'juice')
listbox.insert(4,'fruits')
listbox.insert(5,'salad')

listbox.config(height = listbox.size())

entry = Entry(root)
entry.pack()

add_button = Button(root, text = 'Add', command = add)
add_button.pack()

delete_button = Button(root, text = 'Delete', command = delete)
delete_button.pack()

submit_button = Button(root, text = 'Submit',command = submit)
submit_button.pack()
root.mainloop()