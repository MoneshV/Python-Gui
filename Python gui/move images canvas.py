from tkinter import *

def move_up(event):

    canvas.move(myimage, 0, -10)

def move_down(event):

    canvas.move(myimage, 0,  +10)

def move_left(event):

    canvas.move(myimage, -10, 0)

def move_right(event):

    canvas.move(myimage, +10, 0)




root = Tk()

root.bind('<w>', move_up)
root.bind('<s>', move_down)
root.bind('<a>', move_left)
root.bind('<d>', move_right)

root.bind('<Up>', move_up)
root.bind('<Down>', move_down)
root.bind('<Left>', move_left)
root.bind('<Right>', move_right)

canvas = Canvas(root, height = 500, width = 500)
canvas.pack()

car = PhotoImage(file ='D:\\Python gui\\car48.png')
myimage = canvas.create_image(0,0, image = car, anchor = NW)

root.mainloop()