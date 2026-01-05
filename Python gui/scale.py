from tkinter import *

def submit():
    celicus = scale.get()
    print(f'degree of {celicus}')
root = Tk()

hotimage = PhotoImage(file = 'D:\\python gui\\fire48.png')
hotlabel = Label(root, image = hotimage)
hotlabel.pack()


scale = Scale(root, from_ = 100, to = 0, length = 500, tickinterval = 10, showvalue = 0, resolution = 5, troughcolor = '#699DA0', fg = '#00FF00', bg = 'black')
scale.pack()

coldimage = PhotoImage(file = 'D:\\python gui\\Snowflake48.png')
coldlabel = Label(root, image = coldimage)
coldlabel.pack()

submit_button = Button(root , text ='Submit', command = submit)
submit_button.pack()
root.mainloop()