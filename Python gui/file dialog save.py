from tkinter import *
from tkinter import filedialog

def save():
    file = filedialog.asksaveasfile(initialdir = 'D:\\',defaultextension = '.txt', 
                                    filetypes = [('text file','.txt'),('pdf files', '.pdf'),('all files','*.*')])
    
    if file is None :
        return

    filetext = text.get('1.0',END) # comment this line before using console typing
    # filetext = input('Enter some text to save a file : ') # write in console and save a file.
    file.write(filetext)
    file.close()

root = Tk()
button = Button(root, text = 'save',command = save)
button.pack()

text = Text(root)
text.pack()
root.mainloop()