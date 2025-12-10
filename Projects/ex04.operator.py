#연산자 : 산술, 비교, 논리, 비트, 복합대입, 형변환

#1. 산술
a=10
b=4

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) #나머지 연산자
print(a//b) #몫

#no=int(input('수험번호 입력:'))
#if no%2==1:
 #  print("홀수")
#else:
 #  print("짝수")


#나눗셈의 몫, 나머지값을 한번에 연산하여 결과를 알려주는 기능함수 divmod()
x,y=divmod(a,b)
print('몫:', x)
print('나머지:',y)

#1.부호 변경 연산자 -[단항 연산자]
c=10
print(-c)
c=-10
print(-c)

#제곱을 구해주는 제곱연산자
a=4
print(a**2) #4의 제곱
print(a**3) #4의 세제곱
print(a**(1/2)) #4의 제곱근(루트)

#2.비교연산자
a=10
b=4

print(a>b) #True
print(True)
print(a<b)
print(False)
print(a>=b) 
print(a<=b)
print(a==b) #a와 b가 같다 
print(a!=b) #a와 b가 같지않다

#a변수가 특정범위 안에 있는지 여부
#a가 0~100사이의 숫자인가
a=150

print(0<a<100)

#나이가 20대 인가요?
age=25
print(20<=age<30)

#3.논리연산자 : and or not

#하나의 변수에 대한 범위조건이 아니라..2개변수의 조건을 동시에 체크하는경우도 많음
#[예] 놀이기구탈때) 나이가 10살이상..키가 150이상인 조건만 허요
age=15
height=160
print(age>=10 and height>=150) #두 비교연산의 결과가 모두 True인 경우만, true가 되는 논리연산


#나이가 10살 미만거나 키가 150보다 작다면
print(age<10 or height<150) #2개 비교중 하나라도 true면 true 결과를 주는 논리연산

#미성년자가 아니면 이라는 조건
age=25
#print(age>=20) #성인이냐?

print(not age<20)

#비트연산자(거의 사용안함) --연산에 사용된 피연산자들을 2진수로 바꾸어 각 비트자리끼리 연산수행
print(7&4) #and 비트연산
print(7|4) #or 비트연산
print(7^4) #Exclusive or 비트연산
print(8>>2) #shift 연산. 비트를 오른쪽으로 2칸 밀기
print(8<<2)
print(~10) #0은1로 , 1은 0으로 바꾼다(숫자의 부호도 바뀌어버림)
print()

#5.복합대입 연산자(산술+대입)
a=20

#a 변수가 가진 값을 1 증가시켜라...요청
#증가되려면...연산한 결과를 다시 a변수에 대입해야함
a=a+1
#print('a:', a) #21
a=a+2
#print('a:', a) #23
a=a+10
#print('a:', a) #33

#a 변수가 가진 값을 1 증가시켜라...요청
#a=int(input('입력:'))
#print('a:', a+1) #이렇게 하면 다른가?

#만약 변수의 이름이 길면....
character_age=20
print("age:", character_age)

character_age=character_age+1
print("age:", character_age)

#변수명이 길면 2번쓰는게 은근 짜증...
character_age += 1
print("age:", character_age)

character_age += 5
print("age:", character_age)

character_age += 3
print("age:", character_age)

character_age *= 3
print("age:", character_age)

character_age /= 3
print("age:", character_age)
print()

#6.형변환 연산자[type casting]
a='10'
print(type(a))
#print(a+3) #error
#'10'을 --> 숫자10으로 변환하기
a=int(a) 
print(type(a))
print(a+3)

a='3.14'
#print(int(a)+5.12) #error
a=float(a) #float: 실수(소수점이 있는 수)
print(a+5.12)

#str()형변환 기능---문자열로 변환
print(5+3)  #숫자+숫자 는 산술 더하기
print(str(5)+str(3)) #문자+문자 는 문자열결합 연산. 5'+'3'='53'

#bool() : 단순히 "True"문자열을 True논리값으로 변환하는 것은 아님
#파이썬은 값이 없는 것(0, "",[], None, False)을 제외하고 모두.. 참(True)
a='True'
print(type(a))

a=bool(a)
print(type(a))

a=0
print(bool(a))

a=-5
print(bool(a))

a=""
print(bool(a))

a=" "
print(bool(a))

a=None
print(bool(a))


#나중에 조건문 if문 사용할때 조건에 대해 확인할때 이 개념을 사용함.
#예) 엑셀파일을 읽어들어서 그 데이터를 출력할때
#if table

#일반산수에도 연산자 우선순위가 있듯이...파이썬에도 존재함
print(3+5*6)
print((3+5)*6)

#사실...아래 코드도 연산자 우선순위와 관련있는 내용
num=3+6
print("="*50)
print()

#프로그램에서 사용하는 대부분의 데이터는 문자열이 많음[이름.제목,메모글,리뷰,아이디]
#문자열 데이터를 다루기 위한 연산자와 기능함수들...소개

#1)문자열 연산자 3개  +  *  []
# + 결합연산자
print('aa' + 'bb')

# *반복연산자
print('aa' * 3)
#print('aa'-'bb') #error
#print('aa'/'bb') #error

#문자열에 인덱싱..슬라이싱
s="Hello world"
print(s)
#문자열(문자가 여러개인 것 ..)의 특정 위치 글자를 뽑아올수있음. 문자열끄집어올때
print(s[1]) #인덱스 번호(0번 부터 시작)가 1번인 위치의 값..
print(s[1:7]) #1번부터 ~7번전까지.. [1~6]의 글씨를 뽑아오기.
print(s[1:]) #1번 부터~끝까지
print(s[:7]) #처음부터 7번전까지4
print(s[-1]) #뒤에서 첫번째 요소의글씨
print(s[-5]) #뒤에서 5번째 요소의글씨
print()


#2)문자열이 가진 유용한 기능함수들()...

#문자열의 길이(글자수)를 알려주는 내장함수 len(): length
s="Hello"
print(len(s))

    
# '문자열 데이터'.format()기능---특정서식모양을 만들어 사용하는 기능
money=500
print(money, "만원")
print("{}만원".format(money))
name="sam"
print("이름:{} 나이:{}".format(name, age))
aaa="{}님 반가와요".format(name)
print('만들어진 문자열:',aaa)
print("글자수는:", len(aaa))

#format()의 {}에 들어갈 데이터의 종류룰 미리고정
print("{}    {}".format(10,'aaa'))
print("{:d}    {:d}".format(10,20)) #d(decimal 10진수. 정수만 허용)
print("실수: {:f}".format(3.14)) #float
#print("문자열:{:}".format(nice))


#데이터를 출력할때 표시되는 칸수를 지정할수 있음
hour=1
min=24
sec=7
print(hour, ":",min,":",sec)
print("{:02d}:{:02d}:{:02d}".format(hour,min,sec))


#정수일때..칸수를 지정하는 방법
print("[ ]")
print("[   ]")
print("[{:5d}]".format(100))
print("[{:05d}]".format(100))

#부호가 표시되고 싶다면.
print("[{:+d}]".format(30))
print("[{:+d}]".format(-30))

#부호가 표시되는 영역을 비워놓고 싶다면
print("[{: d}]".format(30))
print("[{: d}]".format(-30))

#부호를 칸의 왼쪽끝으로 배치하기
print("[{:=+8d}]".format(30))
print("[{:=+8d}]".format(-30))


#실수일때..칸수 지정
print("{}".format(3.14))
print("{:f}".format(3.14)) #float를 쓰면 무조건 소수점 아래 6자리 까지 출력됨
print("[{:10f}]".format(3.14)) #float를 쓰면 무조건 소수점 아래 10자리 까지 출력됨

#소수점 아래의 칸수를 지정
print("[{:10.2f}]".format(3.14))
print("[{:.2f}]".format(3.14))

#정수를 소수점으로 표시하기
print("{:.1f}".format(100))

#소수점이 필요하면 찍고. 아니면 찍지 않았으면 좋겠다(정수인지 실수인지 모를때)
print("{:g}".format(100)) #g: generate 자동
print("{:g}".format(3.14)) #g: generate 자동


#문자열(s: string)일때..칸수 지정
print("이것은[{}]입니다.".format('aaa'))
print("이것은[{:s}]입니다.".format('aaa')) #
print("이것은[{:10s}]입니다.".format('aaa'))

#남은 공간의 오른쪽으로 배치
print("이것은[{:>10s}]입니다.".format('aaa'))
print("이것은[{:<10s}]입니다.".format('aaa'))

#진법 표시 (10진수, 8진수, 16진수, 2진수)
print("{:d}".format(10)) #10진수-decimal
print("{:o}".format(10)) #10진수-octal
print("{:x}".format(10)) #10진수-hexadecimal
print("{:b}".format(10)) #10진수-binary

#파이썬 코드로 2진수, 8진수, 16진수를 표기해보기
print("{:d}".format(0o10)) #8진수 표기법
print("{:d}".format(0x10)) #16진수 표기법
print("{:d}".format(0b10)) #2진수 표기법

# 교과서 p95
print("문자 선택 연산자에 대해 알아볼까요?")
print("안녕하세요"[0])
print("안녕하세요"[1])
print("안녕하세요"[2])
print("안녕하세요"[3])
print("안녕하세요"[4])


print("문자를 뒤에서부터 선택해 볼까요?")
print("안녕하세요"[-1])
print("안녕하세요"[-2])
print("안녕하세요"[-3])
print("안녕하세요"[-4])
print("안녕하세요"[-5])


print("안녕하세요"[1:4])
print(len("안녕하세요"))

print("# 연습문제")
print("\\\\\\\\")
print("_"*8)

print("안녕하세요"[1:])
print("안녕하세요"[:3])

print(15, "/", 4,"=", 15/4)

print(3462//17)
print(3462%17)

print(2+2-2*2/2*+2)
print(2-2+2/2*2+2)

# 교과서 p115
pi=3.14159265
r=10
print("원주율=", pi)
print("반지름=",r)
print("원의둘레=", 2*pi*r)
print("원의넓이=", pi*r*r)

number =100
number +=10
number +=20
number +=30
print("number:", number)

#교과서 p120
string= input("입력>")

s='Hello world.  nice world.  good world '
#world 글자를 python이라는 글자로 바꿔주세요
print(s.replace('world', 'python'))
#대소문자는 다른것이라고 생각함
print(s.replace('WorLD','coding')) #바꿀글씨가 없으면 그대로
#만약, 대소문자 상관없이 찾아서 바꾸고 싶다면..
print(s.replace('WorLD.lower()', 'coding'))
#replace를 이용하면 공백문자 제거 가능
aa=s.replace(' ','')
print(aa)