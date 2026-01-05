from tkinter import *

def root():
    new_root = Tk()     # Toplevel()  is linked with the main window if close the main window it automatically close the new window.
    
    old_root.destroy()  # Tk()  is independent window from the main window if close the main window it will not  close the new window.

old_root = Tk()

Button(old_root, text = 'Create a new window', command = root).pack()

old_root.mainloop()
