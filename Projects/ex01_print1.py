100
#이렇게 그냥 값만 쓰면 그 값이 자동으로 출력되지 않음. shell 환경에서는 출력됨.

#1. 파이썬의 기본적인 출력기능 print(Data)

# 프로그램을 데이터를 다루는 것임.
#1) 문자열
#2) 숫자
#3) 논리값

#각각의 데이터 유형(자료형 data type)
print(100)
print(3.14)
#print(hello) -----에러..문자열 data는 반드시 따옴표와 함께 써야함.
print("Hello")
#문자열을 쓸때 작은 따옴표를 감싸도 됨

print('Nice')
#논리값을 출력해보기
print(True)
print('True')
print(3>5)
print(   200  )
print(    "Good")
print("hello world")
print("hello  world")
print('hello  world.@')
print('hello world')
print(300)

print()
print()
print()
print("aaa")
print(3+3,3/3)

#data를 써야하는 자리에..연삭식(계산식)을쓰면 식이 출력되는 것이 아니라, 결과 값이 출력됨.
print(3)
print(3+5)
print("3+5")
print("3+5=2")
print(3,5,3+5)
print(3,"+",5,"=",3+5)


#문자열 안에 특수문자로 사용가능함...단, 사용못하는 것이 2개[큰따옴표, 역슬래시\]
print("Hello 안녕하세요. 1234~!@#$%^&*+_(){}[],.?/'")
print()
print()
print()


#큰따옴표가 나오게 하려면... 작은 따옴표의 문자열로 만들게됨
print('나는 "홍길동" 입니다.')
#작은 따옴표가 출력되게 하려면... 큰 따옴표로 문자열..
print("나는 '홍길동'입니다.")
#만약 한문장안에 큰따옴표와 작은 따옴표를 같이 사용하고 싶다면[특수한 목적의 문자인 역슬래시 사용]
print("나는 '의적'으로 활동하는 \"홍길동\"입니다.")
print("나는 '의적'으로 활동하는 \\"홍길동\"입니다.")
print("나는 '의적'으로 활동하는 \\\"홍길동\\\"입니다.")
print("나는 '의적'으로 활동하는 \\\\"홍길동\"입니다.")

#이 역슬래시 문자는 원래 문자열의 구조에서 벗어난 특수문자여서..이를 익스케이프 문자라고 부름

#익스케이프 문자의 또 다른 사용법
print("Hello" \
"world")
print()
#이스케이프 문자의 사용법. 줄 바꿈을 해주는 특수문자
#\n [new line]
print("안녕하세요. \n반가와요.")
print("Hello\nNice\nGood")
#\t [tab]
print("Hello\tNice")
#여러개의 데이터를 출력하는 기능이 가능함.
print(1020)
print(10,20)
print(100,200,   300)
print(1000,"sam", 3.14, True)

print(3+5)
print()
