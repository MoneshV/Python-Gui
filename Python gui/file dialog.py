from tkinter import *
from tkinter import filedialog

def fileopen():
    filepath = filedialog.askopenfilename(title = 'GUI FILES', initialdir = 'D:\\', filetypes = (('text files', '*.txt'),('all files', '*.*')))
    print(filepath)

    file = open(filepath , 'r')
    print(file.read())
    file.close

root = Tk()

button = Button(root,text ='Open',command = fileopen)
button.pack()
root.mainloop()