from tkinter import *
root = Tk()
root.geometry("420x420")
root.title('Demi')
icon = PhotoImage(file = 'D:\\python gui\\logo.png')
root.iconphoto(True,icon)
root.config(bg= '#6AC4E9')
#  we are going to insert a label inside image

photo = PhotoImage(file ='D:\\python gui\\logo.png')
label = Label(root, 
              text = 'Hello world', 
              font =('Arial',20,'bold'),
              fg = 'white',bg = 'black',
              relief = 'raised', # broder
              bd = 10, # broder width
              padx =15,
              pady = 15, 
              image = photo, # compound is placement of an image
              compound = 'right').pack() # or .place(x = 0 , y = 0)


root.mainloop()