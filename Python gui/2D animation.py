from tkinter import *
import time

WIDTH = 500
HEIGHT = 500
xvelocity = 1
yvelocity = 1

root =Tk()

canvas =Canvas(root, width = WIDTH, height = HEIGHT)
canvas.pack()

bgphoto = PhotoImage(file ='D:\\python gui\\Space.png')
ufo = PhotoImage(file = 'D:\\Python gui\\Ufo48.png')

image_width = ufo.width()
image_height = ufo.height()


myimage = canvas.create_image(0,0, image = bgphoto, anchor = NW)
myimage = canvas.create_image(0,0, image = ufo, anchor = NW)

while True :
    coordinates = canvas.coords(myimage)
    print(coordinates)

    if (coordinates[0]>= (WIDTH - image_width) or coordinates[0]<0):
        xvelocity = -xvelocity
        
    if (coordinates[1]>= (HEIGHT - image_height) or coordinates[1]<0):
        yvelocity = -yvelocity

    canvas.move(myimage, xvelocity,yvelocity)
    root.update()
    time.sleep(0.01)

root.mainloop()