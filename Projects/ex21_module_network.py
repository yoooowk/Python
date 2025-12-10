#데이터 분석을 통한 서비슬 개발하려면 데이터 수립이 필요
#1. 회사나 개인이 가진 매출데어터, 설문데이터, 회원데이터 등 엑셀 파일 같은 형태의 데어터[파일입출력(표준함수 open)]
#2. 날씨정보 , 채용정보, 행사정ㅂㅎ 웹을 통해 서비스 되는 데이터[urlib request, requests, beautifulSoup]

#파이썬에서 웹의 데이터를 불러와서 분석하는 맛보기 수업

#1) 네트워크 작업을 위한 모듈추가

# import urllib

# urllib.request.

from urllib import request

#request라는 하위모듈이 가진 네트워크상의 파일을 열어주는 기능함수를 호출
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.txt'
url= request.urlopen(address) #******************
data= url.read() #************************
print(data)
print()
#한글이 깨진다면..utf-8로 디코딩해야함..
print(data.decode('utf-8')) #****************
print('-'*20)
print()

#2)엑셀파일 같은 표형태의 대량의 값듣을 가진 데이터를 간단한 텍스트로만 제공할때. 어떤 문제가 있는지
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/bbb.txt'
url= request.urlopen(address)
data=url.read()
print(data.decode('utf-8'))
print('-'*20)
print()
#데어터 구별이 안가...분석이 불가능

#3) 데이터구별을 위해 cel별도 띄어쓰기 도입해봄..1차시도 (한줄단위로 엑셀의 행을 처리하고 띄어쓰기로 칸들을 처리)
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ccc.txt'
url= request.urlopen(address)
data=url.read()
print(data.decode('utf-8'))
print('-'*20)
print()
#띄어쓰기 방식의 문제점 확인..값별로 분리해내기..왜 분석하려면 분리해야하니까
str_data=data.decode('utf-8')

#한 행별로 문자열을 분리..[줄 바꿈 문자 \n을 기준으로 문자열을 분리]
lines= str_data.split('\n')
print(lines) 
print(lines[0])
print(lines[1])
print(lines[2])

#그 한줄안에서 칸별로 분리[줄별도 띄어쓰기 ''를 기준으로 문자열을 분리]
values=lines[0].split(' ')
print(values)
#나이 출력해보기?
print('나이:',values[1])
print('전공:',values[2])


values=lines[1].split(' ')
print(values)
#나이 출력해보기?
print('나이:',values[1])
print('전공:',values[2])

#그래서 등장한 칸별로 데이터 구분을 확실히 하기위해....,(콤마)를 구분하로 하는 표기형식이 도입됨(csv)
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ddd.csv'
url=request.urlopen(address)
data=url.read()
print(data.decode('utf-8'))

#분석
lines=data.decode('utf-8').split('\n') #메소드 체이닝기법
print(lines)
print()

#먼저. 제목줄의 글씨들 뽑아오기*****************************
values=lines[0].split(',')
for v in values:
    print(v, end='\t')
print()
print('-'*40)

#제목줄 제외한 값들을 반복문으로 처리***********************
for idx in range(1,len(lines)):
    values=lines[idx].split(',')
    for v in values:
        print(v,end='\t')
    print()
print('-'*30)
print()

#csv와 유사한 파일형식 tsv(tab separated values)도 존재함. ml데어터셋에 존재함
#분석기법은 csv와 같음

#5)csv의 단점인 값들의 식별자를 알기 어렵다흔 문제를 개선한 xml표기 형식(파일형식)
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ggg.xml'
url=request.urlopen(address)
data=url.read()
print(data.decode('utf-8'))

#csv처럼 ... 읽어온 파일형식을 분석(parse)해보기 [split으로 처리하기에너무 번거로움]
#xml문자열을 분석해주는 별도의 모듈이 등장함. 표준모듈임.. 별도의 설치 필요x 단지 import만
import xml.etree.ElementTree as ET

#최상위 요소(element)부터 찾아오기
root= ET.fromstring(data.decode('utf-8'))
print(root)

#student 요소(root) 안에 있는 item이라는 이름을 가진 요소들을 모두 찾기
items=root.findall('item')
print(items)
print(len(items))

#각 item요소 안에 잇는 [이름, 나이, 전공, 주소] 요소들을 분리하기(태그이름으로 요소들을 찾아오기)
for item in items:
    name=item.find('name')
    age= item.find('age')
    major=item.find('major')
    address=item.find('address')

#각요소안에 있는 글씨 데이터 출력
    print(name.text, age.text, major.text, address.text)
print()
print('-'*30)
print()

#6)xml의 불편한점, 시작, 종료 태그문이 글자수를 많이 차지함.그래서 등장항json형식
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/hhh.json'
url=request.urlopen(address)
data=url.read()
print(data.decode('utf-8'))
print(type(data.decode('utf-8')))
print()

#jason표기형식의 문자열을 분석하기 위한 표준모듈추가
import json

#json모듈의기능중 .. json형식의 문자열을 python의 dictionary타입으로 변환해주는 기능 loads()
aa=json.loads(data.decode('utf-8'))
print(type(aa))

#데이터 전체젝목 얻어오기
title=aa['data_title']
print(title)

t_count=aa['total_count']
print(t_count)

t_count=aa['total_count']
print(t_count+2)

items=aa['data']
for item in items:
    print(item['name'],item['age'],item['major'],item['address'])
print()
print('-'*30)
print()


#[별외] 표준모듈인 request의 단점.[한글깨짐 문제, 예외처리를 직접해야함]
try:
    address=address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.txt'
    address=address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aa.txt' #파일명 오류 url오류
    url=request.urlopen(address)
    data=url.read()
    print(data)
except:
    print('에러!!')
print('여기가 코드 마지막...')

#그래서 보통 네트워크 통신작업에   request표준모듈은 조금 미흡함
#해서..외부에서 개발된 네트워크 전용 모듈을 사용함 requests '외부모듈'.. 소개
