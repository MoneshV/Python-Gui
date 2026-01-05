from tkinter import *
def display():
    if x.get() == 1:
        print('You agree !')
    else:
        print('You disagree :(')

root = Tk()

x =IntVar()

ph = PhotoImage(file = 'D:\\python gui\\Python48.png')
check_button = Checkbutton(root,text = 'Agree something ', font =('arial',20),fg= '#00FF00', bg ='black',padx = 10, pady = 10,
                            activeforeground = '#00FF00',activebackground = 'black',variable = x,
                            onvalue = 1, offvalue = 0, command = display, image = ph,compound = 'left' )
check_button.pack()
root.mainloop()