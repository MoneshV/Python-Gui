from tkinter import *
def rad():
    if x.get() == 0:
        print('You ordered Pizza')

    elif x.get() == 1:
        print('You ordered Burger')

    elif x.get() == 2:
        print('You ordered Roll')

    else:
        print('Huh ?')

root = Tk()

x = IntVar()

food = ['Pizza', 'Burger','Roll']

pizzaimage = PhotoImage(file = 'D:\\python gui\\Pizza48.png')
burgerimage = PhotoImage(file = 'D:\\python gui\\Burger48.png')
rollimage = PhotoImage(file = 'D:\\python gui\\roll48.png')

foodi = [pizzaimage,burgerimage,rollimage]

for i in range(len(food)):
    radio_button = Radiobutton(root, text = food[i], value = i,command = rad,image = foodi[i],compound = 'left',font =('arial',20),padx =10 ,pady =10, variable= x, indicatoron =0,width = 375)
    radio_button.pack(anchor = W)
root.mainloop()