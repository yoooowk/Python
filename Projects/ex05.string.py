# 프로그램에서 사용하는 대부분의 데이터는 문자열
#문자열 연산자 와 기능함수들

#문자열 연산자 3개

#1. +결합연산자
print("aaa"+"bbb")

#2. *반복연산자
print("nice"*5)

#3. []인텍싱/슬라이싱 연산자
s="hello world"
print(s[2])
print(s[2:8]) 
print(s[2:]) 
print(s[:5]) 
print(s[-2]) 
print()

#문자열의 길이(len)[글자수]를 알려주는 파이썬의 내장함수
a=len(s)
print("글자수:",a)
print()


#문자열 데이터가 가진 유용한 기능 함수들 알아보기
#1) "".format()---특정한 서식모양으로 문자열을 만들어주는 기능

#2) upper(), lower()---대소문자 변환기능
print("Hello".upper())
print("Hello".lower())

#문자열을 변수에 대입하여 저장하면 변수명으로 기능 사용가능
word='Machine Learning'
print(word.upper())
print(word.lower())
#중요!! 기능을 사용하더라도 원본 문자열은 변경되지 않음
s=word.upper()
print(word)
print(s)
print()

#3) .strip(): 문자열의 양옆의 공백을 제거하는 기능
word='   Hello   '
print("[",word,"]")
print(word.strip())
print(word=='Hello')

word='   Hello   '
print("[",word,"]")
print("[",word.strip(),"]")
#검색어 비교..또는 아이디 비교 작업을 할때 필수로 공백제거 후 비교함
print(word=='Hello')
print(word.strip()=='Hello')

#4) .find() : 특정문자의 인덱스 번호 위치를 찾아주기
s='Hello world.android.ios. ai. world'
print(s.find('world')) #찾은 글씨의 첫번째 글자 인덱스 번호
print(s.find('ANDROID')) #대소문자는 다른 글자임[못찾으면 -1로 나타남]
#혹시 같은 문자가 여러개면.. 앞에서 부턱 검색하기에 앞에 번호만 찾아줌

idx=s.find('world') #idx=index
print(s.find('world',10))
print(s.find('world',idx+1)) #앞에 찾은 글씨 인텍스 번호 다음부터 다시찾아라(idx+1)
print()

#5) in 연산자 [기능함수 아님 ... ()없음]--특정문자가 그 문자열안에 있는지 여부(True/False를 알려주는 연산자)
print(3+5)
print("world" in s)
print("WORLD" in s)
#대소문자 구분없이 특정문자의 존재여부를 알고 싶다면
print("WORLD" in s.upper()) #대문자로 바꿔서 찾아봐주세요

#6) replace  - 글자 바꿔치기...
s='Hello world.  nice world.  good world '
#world 글자를 python이라는 글자로 바꿔주세요
print(s.replace('world', 'python'))
#대소문자는 다른것이라고 생각함
print(s.replace('WorLD','coding')) #바꿀글씨가 없으면 그대로
#만약, 대소문자 상관없이 찾아서 바꾸고 싶다면..
print(s.replace('WorLD.lower()', 'coding'))
#replace를 이용하면 공백문자 제거 가능
aa=s.replace('  ','')
print(aa)


#비속어 걸래내기
s=s.replace("Fuck","^^")

#7) .split() : 특정 문자를 기준으로 글씨를 나누어서 [리스트:여러데이터를 한번에 가지는 변수]로 만들어주는 기능함수
aaa=[10,20,30,40]
print(aaa)

csv='sam,20,seoul'
aaa=csv.split(',')
print(aaa)
print(aaa[0])
print(aaa[1])
print(aaa[2])
print()

#8) isXXX() 기능함수들..

#8.1] 알파벳으로만 이루어졌는가?
print("Hello".isalpha()) #True
print("Hello123".isalpha()) #False

#8.2] 숫자로만 이루어졌나요 (숫자, 로마숫자, 윗첨자)
print("1234".isnumeric())
print("1234abc".isnumeric()) #int()형변환이 가능한지를 알수있음
print("3.1452685".isnumeric())
print("300   ".strip())
print("300   ".strip().isnumeric())
print("Ⅳ".isnumeric())
print("4²".isnumeric())

#8.3] 로마자는 제외한 숫자만 허용(아라비이숫자, 윗첨자)
print("1234".isdigit())
print("1234abcd".isdigit())
print("Ⅳ".isdigit())
print("4²".isdigit())

#8.4] 오직아라비아 숫자만 허용(십진수)
print("1234".isdecimal())
print("1234abcd".isdecimal())
print("Ⅳ".isdecimal())
print("4²".isdecimal())

#8.5] 알파벳과 숫자로만 이루어 졌는가(특수문자 제외)
print("Hello123".isalnum())
print("Hello123!!".isalnum())
print("Hello  123".isalnum())

#8.6] 모두 소문자인가?(띄어쓰기 무시)
print("Hello world".islower())
print("hello world".islower())

#9] count() : 문자열안에 특정 단어가 몇개인지 알려주는 기능함수
# message="EDA(E Data):탐색적 데이터 분석.data를 다양한 각도에서 관찰하고 이해하는 첫번째 단계. 시각화와 통계적기법을 사용하여 data를 분석합니다."
# print('data라는 문자의 갯수 : ', message.count('data'))
# print('data라는 문자의 갯수 : ', message.count('Data'))
# print('data라는 문자의 갯수 : ', message.lower().count('data'))

#위 9개 말고도 문자열에는 많은 기능함수들이 존재함
#나머지는 그때 그때 필요할때 검색하여 사용하세요
#"ㅁㅁㅁㅁ".

# p153 읽어보기



# a=int(input(">1번째 숫자:"))
# b=int(input(">2번째 숫자:"))
# print()

# print("{}+{}={}".format(a,b,a+b))



# r=float(input("반지름을 입력해주세요(r):"))


# string="Hello"
# #string.upper()을 실행하고, string 출력하기
# string.upper()
# print("A지점:",string)
# #string.upper()실행하기
# print("B지점:",string.upper())

output_a="{:15.3f}".format(52.273)
output_b="{:15.2f}".format(52.273)
output_c="{:15.1f}".format(52.273)
print(output_a)
print(output_b)
print(output_c)