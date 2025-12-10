from tkinter import *

#이미지를 보여주는 위젯은 없음. 대신 ..
window=Tk()


img=PhotoImage(file='image/ms21.png').subsample(2)


window.mainloop()

#Pillow Library사용
from PIL import Image, ImageTk  #

#pil을 이용하여 이미지 파일을 불러오기

pil_image=Image.open('image/paris.jpg')
pil_image=pil_image.resize((300,200), Image.LANCZOS) #변환 품질
img2=ImageTk.PhotoImage(image=pil_image)

label2=Label(window, image=img2)
label2.pack()

#버튼 클릭시 이미지를 변경해보기
#버튼 클릭할때 변경할 이미지도 미리 준비해 놓기
pil_image=Image.open('image/newyork.jpg')
pil_image=pil_image.resize((300,200), Image.LANCZOS) #변환 품질
img3=ImageTk.PhotoImage(image=pil_image)

def aaa():
    img=label2.cget('image')  #configure get
    if img==str(img2):
        label2.configure(image=img3)
    else:
        label2.configure(image=img2)

btn=Button(window, text='change image', command=aaa)
btn.pack()









