#변수에 대해서 알아보기
#변수란 데아터를 저장하는 메모리상의 공간

#숫자100을 저장하는 변수를 만들려면, 그값이 무엇인지 의미하는 이름으로 변수명(영문자)을 쓰고...= 데입연산자로 값을 대입하면됨
number=100 #이렇게 값을 가지고 있는 영문자를 만들면 이를 변수라고 부름

print(number) #변수의 이름을 쓰면 그안에 값이 출력됨
print("number") #이거는 number라는 글씨를 출력한거에 불과함


print(number) #변수명을 한번더 사용해도 여전히 잘 출력됨, 소진되는거 아님
print(3+5)
print(number+200)
print(number+number)
print(number*number) #제곱연산
print(3.14*number*number)

#변수는 한번에 한개의 값만 가질수 있음
# 다른값을 대입하면 이전값은 없어짐
#변수에 값을 대입할때 값이 아니라 식을 쓰면 그 결과가 대입됨
number=200+100
print(number)

# = 는 등호연산이 아니다. 양쪽이 같다는 의미가 아님. 오른쪽값을 왼쪽변수에 대입하는 대입연산자 입니다.(참고로 등호는 ==)
# 200=number # (x)

print()
#----------------------------------

#변수의 이름을 어떻게 정하는가 규칙
#1. 가급적 영문자를 써라. 대소문자는 서로 다른글자로 인식, 가급적 소문자로만 써라. 글자수의 제한 거의없다.
#2. 숫자사용할수있다. 단, 첫글자로는 안됨. number1(o) 1number(x)
#3. 특수문자는 오직 _(언더바)만 허용, 변수이름에 띄어씌기도 안됨

#+. 가급적 변수의 이름은 그 값이 어떤값인지 알수있는 의미를 가진 영문자를 사용할것을 권장함.
# [이름, 나이, 성별, 집주소, 회사주소, 성인여부]
name="홍길동"
age="20" 
gender="male"
home_address ="seoul" #두단어이상을 사용하여 변수명을 지정해야하는 경우도 아주 많음, 두단어에 구분자 추가
company_address="anyang"
is_adult=True


#언더바로 구분하는 표기법을 [스네이크(뱀) 표기법]이라고 부름
#다른 유명한 표기법 2개 더 존재.
#camel(낙타)표기법 : homeAddress[파이선 제외한 다른 모든 프로그램 언어들의 변수명 짖는 표기법]
#쌍봉낙타 표기법(pascal case) :HomeAddress [클래스라는 문법에 이름을 정할때 사용됨]..파이썬에서도
#파이썬에서 [변수, 함수]는 (소문자)스네이크 표기법을 쓴다.[클래스]는 파스칼표기법을 사용을 권장함

#가끔은 그 의미를 나타내는 영단어를 모를수도 있을텐데,  (구구단(times table의 단 값을 저장)
#모를때는 그냥 소리나는 대로 그냥 알파벳 사용. ex) dan(단) = 6
# 영문자를 권장하지만.. 한국에 대한 국뽕이 너무 심하면
나이=30
print(나이)
#원래 파이썬은 한글이름을 식별자로 사용하면 에러임
#파이썬3버전 이상의 인터프리터(통역가)가 알아서 알파벳으로 변경해서 동작함

#데이터를 저장하는 공간을 '변수'라고 부르는 이유
#가지고 있는 값을 변경 할수 있다는 것을 강조하고 싶어서
100 #이건 언제나 100. 리터럴 상수 라고 부름

#변수는 값이 변경될수있는것을 의미함
number=300
print(number)

#변수는 한번에 1개만 가질수있기에 다른값을 저장하고 싶다면
#새로운 변수를 만들어서 대입해야함
#[10,20]2개변수 필요
number1=10
number2=20

#변수끼리 연산도 가능함
print(10,"+",20, "=", number1+number2)
print(number1+number2)
print(number1,"+",number2,"=",number1+number2)

#어제의 복습. 여러개의 출력을 조금 편하게. ...."".format()기능 
print("{} + {} ={}")
print("{} + {} ={}".format(number1,number2,number1+number2))
#더 새로운 문법. f-string
print(f"{number1} + {number2} = {number1+number2}")

#당연히 값이 없는 변수
#print(number3
#--------------------------
#변수는 데이터를 지정하는것임
#근데 데이터는 숫자만있는것은 아님
#이 종류들을 파이썬을 구분하여 사용함, 이 종류들을 파이썬에서는 Data Type 이라고 부름

#파이썬은 여러종류의 데이터 유형을 구분하여 명칭을 정해놓음
#이 명칭을 이해하는 것은 앞으로 매우 중요함
#1. 기본 자료형: 숫자(int, float), 문자(열) str, 논리값 bool(true, false)
#2. 배열 자료형 : list, tuple, dictionary, [set]
#3. 값이 없는 자료형 : None
#4. 개발자가 만드는 자료형 : [class라는 문법을 통해 설계]

#파이썬은 각 데이터의 자료형을 알려주는 기능이 내장되어 있음(function_함수)
print(type(100) ) #정수
print(type(3.14)) #실수
print(type('hello')) #문자열
print(type("hello")) #문자열
print(type(True)) #논리값
print(type(3+5)) #식의 결과 자료형
print(type(5>10))
print()

#파이썬의 변수는 어떤 자료형이든 저장이 가능
a=10
print(a)

b=5.26
print(b)

c=False
print(c)

d=5>3
print(d)

e="sam"
print(e)

#변수들이 가진 자료형을 출력
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print("----------------------------")
print()

#C,Java, kOLIN 같은 컴파일 언어들은 변수를 만들때 저장할수 있는 값의 자료형이 고정되어 있음[정적 타입 언어]
# 파이썬, javastript 같은 인터프리터 언어들은 변수에 저장하는 값의 자료형이 달라도 모두 저장됨[동적 타입 언어]

#data라는 이름의 변수 선언(만들다)
data=10
print(data)
print(type(data))

data=3.14
print(data)
print(type(data))

data=False
print(data)
print(type(data))

data="sam"
print(data)
print(type(data))

#data= robin
robin=1000
data=robin
print(data)
print(type(data))

data='100'
print(data)
print(type(data))

#그렇기에
#print(data+20) #error 문자+숫자 는 에러

#그럼에도 불구하고 산술적인 덧셈을 하고 싶다면"100"--->100로 변환 요청
#파이썬은 문자열을 숫자로 변환해주는 기능함수가 존재함
print(int(data)+20)

data='nice'
#print(int(data)+30) #error-숫자모양의 문자열만 int로 바꿀수있다


#data='537 45'
#print(int(data)+10) #error 공백문자도 문자열내용이기에 int로 바꿀수없다

data="3.14"
#print(int(data)+20)

data="3.14"
print(float(data)+20) #소수점이있는 숫자는 int는 불가능...에러

#float()은 정수 숫자 모양도 변환가능
data="1000"
print(float(data))

#나머지 기본 자료형..str(), bool()
#[잠깐..] +연산은 숫자일때는 덧셈연산임
print(10+20) #문자연산자
#문자열에 + 연산을 하면 두문자열이 결합된 하나의 새로운 문자열로 바뀜
print("aaa"+"bbb") #이때 +는 결합연산자(concatenate)라고 부름
print("aaa","bbb")
print("aaa" + " " +"bbb")

num=10
print("aaa"+ str(num))

#자동으로 증가하게하는..
no=1
print('학생'+str(no),50)
no=2
print('학생'+str(no),50)
no=3
print('학생'+str(no),50)

num=3.25
print("bbb"+str(num))

#값이 없음을 논리값으로 변환하고 싶을때 사용
#값이 없음 이라는 개념은 파이썬에서는 0

print(bool(0))
print(bool(1))
print(bool(-1))
print(bool("1"))
print(bool("aaa"))
print(bool(""))

aaa=None
print(aaa)
print(type(aaa))
print("-"*30)

#나이를 보여주는 프로그램
#print('당신의 나이는:',20) #언제나 20

#age=20
#print('당신의 나이는:',age)
#이렇게 숫자를 직접개발자가 대입하면 그냥 값이 나옴
#이건 사용자의 데이터가 아님

#그래서 사용자가 본인의 데이터를 키보드를 통해 입력하도록
#파이썬에서 키보드입력을 받아주는 기능 함수가 존재합니다. input()

#사용자의 나이를 저장
#age=값
#age=input('당신의 나이를 입력하세요: ')
#print('입력받은 나이:', age)

#name=input('당신의 이름을 입력하세요:')
#print('이름:',name)

#숫자, 문자열 모두 잘 받아짐. 특별히 더이상볼게 없어보이지만...
#아주 중요한 특징....input()기능은 키보드의 모든 입력은 데이터의 모양과 상관없이 '문자열'이라고 생각함
#print(10+"20")

#age=input('나이:') #age 변수에 입력된 값은 숫자키보드를 눌러도 문자로 입력됨. "3"
#print('당신의 나이보다 5살 많은 나이는:',int(age)+5)

#소수점 숫자 입력받아 연산해보기
average=input('평균을 입력하세요: ')  #"85.7"---> 85.7
print('평균값:',float(average)+1.5)

#예1)사용자로 부터 정수 2개를 입력받아서 덧셈해주는 프로그램만들기
num1=input('숫자1입력:')
num2=input('숫자2입력:')

print(num1,num2)
print("덧셈결과:", int(num1)+int(num2))