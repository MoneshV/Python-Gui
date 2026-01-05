from tkinter import *

def submit():

    food = []
    for i in listbox.curselection():
        food.insert(i, listbox.get(i))

    print('you order :')
    for j in food:
        print(j)

def delete():
    for i in reversed(listbox.curselection()):
        listbox.delete(i)


def add():

    listbox.insert(listbox.size(), entry.get())
    listbox.config(height = listbox.size())


root = Tk()

listbox = Listbox(root, font =('constantia',15), selectmode = MULTIPLE)
listbox.pack()

listbox.insert(1, 'Parrotta')
listbox.insert(2, 'Fried rice')
listbox.insert(3, 'Soup')
listbox.insert(4, 'chicken')
listbox.insert(5, 'Briyani')

listbox.config(height = listbox.size(), bg = 'black',fg ='white')

entry = Entry(root)
entry.pack()

addButton = Button(root, text = 'ADD ITEM', command = add)
addButton.pack()

deleteButton = Button(root, text ='DELETE ITEM', command = delete)
deleteButton.pack()

submitButton = Button(root, text = 'SUBMIT', command = submit)
submitButton.pack()
root.mainloop()