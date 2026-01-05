from tkinter import *

#  Frame is a container to group and hold the widgets.

root = Tk()

frame = Frame(root, bg = 'pink', relief = 'sunken', bd = 5)
frame.pack()

Button(frame, text = 'W', font = ('free ink', 25), width = 3).pack(side ='top')
Button(frame, text = 'A', font = ('free ink', 25), width = 3).pack(side =LEFT)
Button(frame, text = 'S', font = ('free ink', 25), width = 3).pack(side =LEFT)
Button(frame, text = 'D', font = ('free ink', 25), width = 3).pack(side ='left')

root.mainloop()