
import sys
import os


def resource_path( path ):
    try:
        base_path=sys._MEIPASS
    except:
        base_path=os.path.abspath('./')
    #2개의 경로를 합성해주는 기술
    return os.path.join(base_path,path)

from tkinter import*

window=Tk()

img= PhotoImage(file=resource_path('resources/image/ms19.png'))
label=Label(window, image=img)
label.pack()




window.mainloop