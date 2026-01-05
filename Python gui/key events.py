from tkinter import *

def press(event):
    # print('you did something')
    # print( 'you pressed :' + event.keysym)
    label.config( text =event.keysym)


root = Tk()

# root.bind(events, function)

root.bind('<p>', press)
root.bind('<Key>', press)

label = Label(root, font =('arial',100))
label.pack()

root.mainloop()