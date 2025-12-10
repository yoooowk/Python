#tkinter file choice &viewer

#기능요구
#1. 파일선택버튼을 누르면 엑셀파일 선택할수 있어야함
#2. 선택한 파일경로는 entry요소에 보여야함
#3.'파일읽기'버튼을 누르면 해당경로에 엑셀파일을 판다스로 읽어야함
#4. 그래프보기 버튼을 누르면 숫자데이터들이 선 그래프로 보여야함
#5. 엑셀 데이타 보기 버튼을 누르면 다시 표 형태으 데이터가 보여야함
#7.1 전역변수 선언 -- 이 .py파일을 어디서든 인식이 가능한 변수
df=None #엑셀파일을 판다스로 읽어서 표형태로 데이터를 가지고 있는 객체참조변수



#버튼 클릭시 실행될 코드가 작성된 영역(함수_function기능) 정의 ~~~~~~~~~~~~~~~~~~~~~~~~~

#6. 파일 선택버튼 클릭시 동작할 기능 코드(함수)
def clicked_file_chooser():
    #윈도우 탐색기 처럼 마우스로 파일을 선택할수 있도록 하는 파일 선택기를 띄우기.[tkinter 모듈안에 하위모듈로 filedialog 이용]
    file_path=filedialog.askopenfilename(title='엑셀 파일 선택', filetypes=[ ('엑셀파일','*.xlsx *.xls') ])
    if file_path:
        entry.delete(0,END)
        entry.insert(0,file_path)
        

#7. 파일 읽기 버튼 클릭했을때 동작할 기능코드(함수)
def clicked_file_read():
    #이 함수안에서 df를 사용하면 이는 전역변수임을 명시
    global df
    file_path=entry.get()
    if not os.path.exists(file_path): #파일경로가 없냐?
        messagebox.showerror('파일읽기 오류', '파일을 찾을수가 없습니다.')
        #에러가 났으니, 더이상 파일읽기 가능을 수행할 필요가 없으므로 함수의 동작을 멈춤
        return
    #파일이 존재하는 상태이므로 판다스를 이용하여 file_path의 엑셀파일을 읽어서 dataframe으로 만들기
    df=pd.read_excel(file_path)
    #잘 읽어졌는지 콘솔창에 출력해보기
    print(df)

    #데이터가 확인 되었으니,  gui위젯으로 데이터들 보여주기...이 작업이 좀 복잡할거임
    #그래서 이 위치에 작성하면 지저분해 질듯
    #또한 엑셀데이터 보기 버튼이 클릭되었을때도 이 df를 보여주는 작업을해야함
    #그래서 이작업을 변도의 함수에서 수행
    show_data()

#8. showdata 함수 정의
def show_data():



#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~




#0. 필요한 라이브러리 추가
from tkinter import*
from tkinter import filedialog, messagebox, ttk  
import os 
import pandas as pd


#1. 최상위 윈도우 위젯 만들기
window=Tk()
window.title('엑셀 파일 뷰어')
window.geometry('800x600-100+50')

#2. 파일선택 영역 frame
frame_top=Frame(window)
frame_top.pack(fill='x',padx=10, pady=5)

#3. 파일경로를 직접 입력하거나 선택된 파일 경로가 보여지는 entry위젯
entry=Entry(frame_top, width=60)
entry.pack(side='left',padx=5)

#4. 파일선택버튼
btn_file_chooser=Button(frame_top, text='파일선택', command=clicked_file_chooser)
btn_file_chooser.pack(side='left', padx=5)

#5.파일읽기버튼
btn_file_read=Button(frame_top, text='파일읽기', command=clicked_file_read)
btn_file_read.pack(side='left', padx=5)
#----------------------------------------------------

#8.1 [엑셀 데이터 보기] [그래프보기] 보여주는 위젯들

#위 파일선택영역과 시각적으로 구분하기 위해 구분선 위젯(separator)사용.. 이 위젯은 tkinter안에 ttk하위모듈에 존재함
separator=ttk.Separator(window, orient='horizontal') #수평선
separator.pack(fill='x', pady=10)























window.mainloop()




































