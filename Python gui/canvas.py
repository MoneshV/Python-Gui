from tkinter import *

root = Tk()

canvas = Canvas(root, height = 500, width = 500)
canvas.create_line(0,0,500,500, fill = 'blue', width = 5)
canvas.create_line(0,500,500,0, fill = 'red', width = 5)
canvas.create_rectangle(100,100,250,350, fill = 'yellow', width =5)
canvas.create_oval(50,50,150,150, fill = 'purple', width = 5)

points = [250,0,500,500,0,500]
canvas.create_polygon(points, fill = 'blue',outline ='black',width = 5)
canvas.pack()

root.mainloop()