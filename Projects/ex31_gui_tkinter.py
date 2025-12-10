#python desktop GUI 만들기

#표준모듈인 tkinter 사용[tk(툴킷)interface]

from tkinter import * #tkinter모듈안에 있는 모든 클래스, 함수, 변수, 상수들을 모두 import
#gui화면을 구성하는 구성요소들을 tkinter에서는 [위젯]이라고 부름
#위젯종류 크게 2종류 가 있다
#1. 컨테이너용 위젯[다른위젯을 담기위한 위젯임]: tk, frame ....
#2. 단순위젯:label, button, entry...

#gui 프로그램의 재작프로세스 :최상위 위젯을 만들고, 그안에 원하는 위젯들을 배치관리자를 통해 배치..
#1]최상위 윈도우 창 객체 생성
window= Tk()

#화면구성은 최상위 위젯의 mainloop요청전에 추가해야함
#3] 윈도우 창의 제목 설정
window.title('this is python gui')

#4] 윈도우 창크기 + 위치 설정
window.geometry('400x200+100+50') #너비x높이+x축+y축
window.geometry('400x200-100-50') #너비x높이+x축+y축
window.geometry('400x500-100+50') #너비x높이+x축+y축4

#5]창크기 조절을 막아놓을 수 있음
window.resizable(False,True)  #이처럼 여러가지로 표현가능
window.resizable(height=False)  #이처럼 여러가지로 표현가능
window.resizable(0,1)   #이처럼 여러가지로 표현가능
window.resizable(width=0,height=1)  #이처럼 여러가지로 표현가능

#gui의 윈도우 창에는 print()로 출력안됨.. 글씨를 보여주는 위젯(구성요수)을 만들어서 그 안에 글씨를 쓰고 윈도우에 배치
#6] Lable
label=Label(window,text='Hello. Python GUI') #이 라벨 위젯이 붙을 컨테이너 위젯을 지정, 보여줄 글씨를 지정
#라베을 적절한 위치에 배치해주는 기능. pack():추후 수업
label.pack()

#글씨를 하나더 보여주려면,, 또 다른 label위젯 필요..글씨 색상, 배경 변경
label2=Label(window, text='Nice to meet you',bg='yellow', fg='blue')
label2.pack()

#사이즈를 지정해보기
label3=Label(window, text='안녕하세요', bg='black',fg='white',width=10, height=3)
label3.pack()

#폰트 크기 지정해보기
label4=Label(window, text='have a good day. 반가와요', font='times 20 bold italic') #글꼴,크기,볼드체,이탤릭
label4.pack()

#7]버튼추가
def aaa():
    print('clicled!!!')

btn=Button(window, text='눌러주세요', padx=10,pady=10, command=aaa) #패딩 x, y, command:버튼클릭시 실행될 함수의 이름만..여기서 함수는 버튼보다 먼저 정의 되어 있어야함
btn.pack()

#8]버튼클릭할때 레벨이 보여주는 글씨 변경
label5=Label(window, text='hello world')
label5.pack()

num=0
def bbb():
    global num  #여기서 globle = 밖에 있는 num을 쓰겠다는 뜻
    num=num+1
    label5.config(text='clicked button:' + str(num))
    
btn2=Button(window, text='change text',command=bbb)
btn2.pack()


#9] entry : 사용자로 부터 한줄 텍스트를 입력받는 위젯
entry = Entry(window)
entry.pack()

#버튼 클릭할때 ENTRY에 써있는 글씨를 LABEL에 보여주기
def ccc():
    value=entry.get()
    label6.config(text=value)

btn3=Button(window, text='입력완료',command=ccc)
btn3.pack()

label6=Label(window, text='')
label6.pack()


#10] 여러줄 입력이 가능한 위젯
text=Text(window, width=30, height=3)  #30칸, 3줄
text.pack()

#11] 버튼 클릭할때 경고창(알림창) 보이기
from tkinter import messagebox #하위모듈을 import

def ddd():
    value=text.get('1.0',END) #1.0:첫번째줄(1)의 첫번째칸(0)에서 부터 끝까지 값을 읽어와라
    messagebox.showinfo('메세지값',value) #알림창의 제목, 메세지
    
btn4=Button(window, text='메세지 읽기', command=ddd)
btn4.pack()













#2_마지막] 최상위 윈도우가 화면에 보여지며, 사용하즤 마우스 이동, 클릭, 버튼 클릭같은 이벤트처리를 지속적으로 수행하도록 요청하면 화면에 윈도우가 보임
window.mainloop()



















