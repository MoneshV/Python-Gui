from tkinter import *

def mouse(event):
    print(f'Mouse cooridinates : {str(event.x)}, {str(event.y)}')
root = Tk()

# root.bind(events,functions)

root.bind('<Button-1>', mouse) # left click
root.bind('<Button-3>', mouse) # right click
root.bind('<Button-2>', mouse) # scroll wheel
root.bind('<ButtonRelease>', mouse) 
root.bind('<Enter>', mouse) # enter the root 
root.bind('<Leave>', mouse) #leave the root
root.bind('<Motion>', mouse) # where the mouse moved

root.mainloop()