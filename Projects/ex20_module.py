#모듈 

#하나의 py파일에 모든 코드와 기능을 작성하여 복잡함. 기능별로 관리거나 재사용하기 어려움.
#모듈은 여러상수값이나 기능함수들을 가지고 있는 파일의 집합체임(일종의 폴더)

# 파이썬 모듈의 종류
#1. 표준 모듈 : 파이썬을 설치할때 같이 내장되어 설치된 모듈들. 그래서 별도의 설치없이 그냥 import만 하면 됨(내장함수는 아님. import 없이는 사용불가)
#2. 외부 모듈 : 사용하려면 별도의 다운로드 및 설치작업이 요구되는 모듈들. [ 이런 외부모듈을 설치해주는 프로그램 pip(CLI로 환경으로 모듈을 설치) pip install pandas]

# 먼저 표준 모듈 중 활용이 많은 모듈들

#1. math 모듈 : 수학적인 연산기능(함수)들을 모아놓은 폴더같은 모듈
import math # 모듈 적용

print(  math.sin(1) )
print(  math.cos(1) )
print(  math.log(1000, 10) ) # x, 밑수  .. [뜻. 밑수를 몇승하면 x값이 되는가?]
print(  math.floor(3.7) ) #소수점 아래 내리기..
print(  math.ceil(3.1) ) #소수점 아래 올리기..
#반올림은.. math모듈이 아니라.. 표준함수에 존재함
print( round(3.7) )
print( round(3.2) )

#1.1 모듈 사용할때 마다 모듈명. 쓰는거 은근 짜증..모듈명이 길면.. 쓰기 불편해서 다른 이름으로 바꿔 부르기
import math as m
print( m.pow(4,2) ) #pow(): 4의 2제곱

#1.2 줄여쓰는 모듈명 조차도 짜증...모듈명없이 필요한 함수만...뽑아서..import
from math import floor,ceil
#뽑아온 함수를 마치 내장함수인양...그냥 사용
print( floor(2.5) )
print( ceil(2.5) )

#함수 말고 값도 있음.
print(math.pi)
print()

#----------------------------------

#2. random 모듈: 랜덤값 생성. 관련기능
import random

print(random.random()) #0.0000~0.9999999999........
#만약 0~9중의 하나의 숫자를 생성하려면(정수만)
num=math.floor(random.random()*10)
print(num)

#위 계산을 쉽게해주는 기능 함수가 존재함.
print(random.randrange(10)) #0~9
print(random.randrange(5,16)) #5~15

#리스트의 요소중에서 랜덤하게 값을 선택하는 기능
aaa=[1,2,3,4,5]
print(random.choice(aaa)) #랜덤하게 값1개를 선택
print(random.sample(aaa,3)) #임의의 값3개를 선택---리스트로 리턴

#[예]로또 번호 추천
lotto=list(range(1,46)) #1~45
print(lotto)

#번호45개중 무작위로 6개 추출하기
nums=random.sample(lotto,6)
print(nums)

#낮은번호 순으로 정렬
nums.sort()
print(nums)
print('-'*30)
print()
#---------------------------------------------------------

#3. os모듈 : 운영체제와 관련된 모듈
import os

print('현재의 운영체제:', os.name) #nt: windows, posix: mac or...
print('현재 작업폴더:', os.getcwd()) #current working directory
print('현재 폴더안에 있는 파일과 폴더 목록들:', os.listdir())


#폴더 만들기*********************************************
#os.mkdir('image') #만약 이미존재하는 폴더라면...만들수 없음(에러 남)
if not os.path.isdir('image'):
    os.mkdir('image')

#폴더 삭제
if os.path.isdir('image'):
    os.rmdir('image')

#파일 이름 변경 ----새롤운 파일을 만들고 이름을 변경해보기
with open('nice.txt','w',encoding='utf-8') as file:
    file.write('hello python..')

#os. rename('nice.txt', 'good.txt')
if os.path.exists('good.txt'): #변경하려는 파일명이 있는지 확인
    #원래는 변경못하도록해야하지만 지금은 연습으로 그 파일을 제거하고...이름을 변경
    os.remove('good.txt')
    os.rename('nice.txt','good.txt')
print()

#명령프롬프트(터미널)에서 명령어로 실행했던 명령어를 코드로 실행할수있음

os.system('dir')

os.system('python ex01_print1.py')

#change 디렉토리 명령은 일부 안됨. change 디렉토리 전용함수를 이용해야함
#os.system('cd..')
print(os.getcwd())

os.chdir('..')

print(os.getcwd())

#4. datetime 모듈: 날짜와 시간 기능 모듈
import datetime

#현재 날짜와 시간을 얻어오기
now=datetime.datetime.now()
print(now)
print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.second)

#원하는 날짜로 변경 가능함
future=now.replace(year=(now.year+1))


#기간대용어
#GMT시간: 그리니치 천문대 기준 시간... 경도0(런던시간대). 한국=GMT+0900
#UTC시간: GMT를 기반으로 하되..지역별 시간대와 상관없이..1970년 1월1일 0시0분0초를 기준으로 밀리초마다 카운트 한 원자시간 값. 세계협정시.