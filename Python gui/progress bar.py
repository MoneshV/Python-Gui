from tkinter import *
from tkinter.ttk import *
import time

def start():

    GB = 50
    download = 0
    speed = 1

    while (download < GB):

        time.sleep(0.05)
        bar['value'] += (speed /GB) * 100
        download += speed
        percent.set(str(int((download / GB) * 100)) + '%')
        text.set(str(download) + '/' + str(GB) + str('completed'))
        root.update_idletasks()
        


root = Tk()

percent = StringVar()
text = StringVar()

bar = Progressbar(root, orient = 'horizontal', length = 300)
bar.pack(pady = 10)

percentlabel = Label(root, textvariable = percent).pack()

tasklabel = Label(root,textvariable = text).pack()

Button(root, text ='Download', command = start).pack()

root.mainloop()