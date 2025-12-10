# 네트워크 상의 이미지 파일을 다운로드 하는 프로그램

#request[외부모듈이기에 - 별도 설치필요(터미널 > pip install request )]
import requests
address='https://cdn.pixabay.com/photo/2021/02/12/12/19/starbucks-6008411_1280.jpg' 
address='https://cdn.pixabay.com/photo/2023/12/07/06/56/women-8434932_640.jpg'#이미지 파일의 인터넷경로(url)
address=input('다운로드를 원하는 이미지의 url을 입력:')
response=requests.get(address)
print('응답코드번호:', response.status_code)
#print('읽어들인데이터:', response.text) #이미지는 글씨가 아님..알수없는 글씨들이 표시됨
#이미지는 2진수의 픽셀정보를 가지고 있는 데이터 파일임.
#response 응답객체는 본인이 읽어온 바이너리데이터를 16진수로 보여줄수있음
print(response.content)
print()

#읽어온 이미지 파일데이터 덩어리를 내 컴퓨터에 파일로 저장하기(파일처리 표준 함수 open())
# file=open('download/bbb.jpg','wb') #wb: write binary
#파일명이 같으면 덮어쓰기가 되기에 중복되지 않는 파일명을 만들어야함
#가장 많이 활용되는 방법은 날짜와 시간 정보를 이용하여 파일명을 생성
import datetime
now=datetime.datetime.now()

# file_name='IMG_'+ str(now)
# file_name=file_name.replace(' ','')
# file_name=file_name.replace('-','')
# file_name=file_name.replace(':','').replace('.','')
# file_name=file_name + ".png"


#날짜를 이용한 특정서식모양(format)으로 만들어 주는 기능이  now시간객체에 이미 존재함
file_name='IMG_' + now.strftime('%Y%m%d%H%M%S') + ".png"

print(file_name)

file=open('download/'+ file_name, "wb")
file.write(response.content) #바이너리 데이터를 파일에 쓰기(저장)
file.close()




