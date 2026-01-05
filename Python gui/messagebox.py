from tkinter import *
from tkinter import messagebox

def click():

    # messagebox.showinfo(title = 'This is info ! message', message ='Have you practicing a coding daily!')
    #messagebox.showwarning(title = 'This is WARNING message!', message ='Have you practicing a coding daily!')
    # messagebox.showerror(title = 'This is Error message!', message ='This contain Virus !')


    
    # answer = messagebox.askokcancel(title = 'This is ok cancel message!', message ='Do you like coding !')
    # if answer == True :
    #     print( 'I also like coding :)')
    # else:
    #     print('why dont you like coding :(')



    # answer = messagebox.askretrycancel(title = 'This is retry cancel message !', message = 'try again !')
    # if answer == True :
    #     print('Try again')
    # else:
    #     print('something went wrong')



    # answer = messagebox.askyesno(title ='This an yes or no message !', message = ' do you like coding ?')
    # if answer == True :
    #     print('I also like coding :)')
    # else:
    #     print('Dont you like coding :(')




    # answer = messagebox.askyesnocancel(title ='This an yes or no message !', message = ' do you like coding ?')
    # if answer == True :
    #     print(' like coding')
    # elif answer == False :
    #     print('dont like coding')
    # else:
    #     print('what purpose of learning this')


    # answer = messagebox.askquestion(title =' This is question message',message = 'do you like cake ?')
    # if answer == 'yes':
    #     print ('i love cake')
    # else:
    #     print('dont like cake')



    answer = messagebox.askquestion(title =' This is question message',message = 'do you like cake ?',icon = 'warning')
    if answer == 'yes':
        print ('i love cake')
    else:
        print('dont like cake')


root = Tk()
button = Button(root, command = click, text = 'Click me !')
button.pack()
root.mainloop()