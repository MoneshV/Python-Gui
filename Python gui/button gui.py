from tkinter import *
root = Tk()
root.geometry("500x500")
root.title('Button gui')
root.config(bg = '#819AA4')
photo = PhotoImage(file = 'D:\\python gui\\click.png')
count = 0
def click():
    global count
    count += 1
    print(f"You clicked the {count}")

button = Button(root,
                text ='click me !',
                command = click,
                font =('comic sans',20),
                fg = '#00FF00',
                bg = 'white',
                activeforeground = '#00FF00',
                activebackground = 'white',
                state = 'active',#  default is in an active change to disable
                image = photo,
                compound = 'top').pack()
root.mainloop()