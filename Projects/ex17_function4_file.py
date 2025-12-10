#파일처리(입력 출력)를 위한 파인썬의 표준 내장 함수

#1. 파일에 내가원하는 데이터를 저장하기--파일명을 경로 없이 쓰면 이 파이썬 파일 .py 이 있는곳과같은위치에 만들어짐(이미 그 파일이 있으면 덮어쓰기. 없으면 생성)
file=open('aaa.txt','w', encoding='UTF-8') #mode: write. append, read

file.write('This is python programming....한글도 되나??')

#파일쓰기가 종료되면 반드시 스트림을 닫아야함. 리소스 낭비
file.close()

#2. 파일에서 텍스트 데이터 읽어오기
file=open('aaa.txt','r',encoding='UTF-8')#파일명이 없으면 ...못 읽어오기에 ..만들어주지 않고.. 그냥 안 읽어짐..
contents= file.read()
print('파일에서 읽을 텍스트:',contents)

file.close()