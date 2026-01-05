from tkinter import *

def submit():
    get = text.get("1.0",END)
    print(get)

root = Tk()

text = Text(root, bg = 'lightyellow',fg= 'purple',padx =20,pady =20, font =('comicsans',15),height = 10, width =20)
text.pack()

button = Button(root,text ='Submit',command = submit)
button.pack()

root.mainloop()