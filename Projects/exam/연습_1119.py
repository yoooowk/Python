# x=10
# under_20=x<20
# print("under_20:",under_20)
# print("not under_20:",not under_20)

# #입력을 받습니다
# number=input('정수 입력:')
# number=int(number)

# #양수조건
# if number>0:
#     print('양수입니다.')

# #음수조건
# if number<0:
#     print('음수입니다.')

# # 0조건
# if number==0:
#     print('0입니다.')

#날짜/시간과 관련된 기능을 가져옵니다.
import datetime

#현재 날짜/시간을 구합니다.
now = datetime.datetime.now()
#출력합니다.
print(now.year, '년')
print(now.month,'월')
print(now.day,'일')
print(now.hour,'시')
print(now.minute,'분')
print(now.second,'초')

#날짜/시간과 관련된 기능을 가져옵니다
import datetime
#현재 날짜/시간을 구합니다.
now=datetime.datetime.now()
#출력합니다.
print("{}년{}월{}일{}시{}분{}초".format(now.year,now.month,now.day,now.hour,now.minute,now.second))

# #입력을 받습니다.
number=input('정수입력:')
last_character=number[-1]
last_number=int(last_character)
if last_number==0\
or last_number==2\
or last_number==4\
or last_number==6\
or last_number==8:
    print("짝수입니다.")
if last_number==1\
or last_number==3\
or last_number==5\
or last_number==7\
or last_number==9:
    print('홀수입니다.')

    #입력을 받습니다.
    number=input("정수입1:")
    last_character=number[-1]
    if last_character in "02468":
        print('짝수입니다')

    if last_character in "13579":
        print('홀수입니다.')


# 나머지연산자를 활용하여 짝수와 홀수 구분
number=input('정수입력2')
number=int(number)

if number%2==0:
    print('짝수입니다.')

if number%2==1:
    print('홀수입니다.')

#if조건문에
number=input('정수입력3')
number=int(number)
if number % 2==0:
    print('짝수입니다.')
else:
    print('홀수입니다.')


#계절구하기
import datetime
now=datetime.datetime.now()
month=now.month
if 3<=month<=5:
    print('봄 입니다')

elif 6<=month<=8:
    print('여름입니다.')
elif 9<=month<=11:
    print('가을입니다.')
else:
    print('현재는 겨울입니다.')

#유머를 조건문으로 구현하기
score=float(input('학점입력'))
if score ==4.5:
    print('신')
elif 4.2<=score<4.5:
    print('교수님의 사랑')
elif 3.5<=score<4.2:
    print('현 체제의 수호자')
elif 2.8<=score<3.5:
    print('일반인')
elif 2.3<=score<2.8:
    print('일탈을 꿈꾸는 소시민')
elif 1.75<=score<2.3:
    print('오락문화의 선구자')
elif 1.0<=score<1.75:
    print('불가촉 천민')
elif 0.5<=score<1.0:
    print('자벌레')
elif 0<score<0.5:
    print('플랑크톤')

#유머를 조건문으로 구현하기
score=float(input('학점입력'))
if score ==4.5:
    print('신')
elif 4.2<=score:
    print('교수님의 사랑')
elif 3.5<=score:
    print('현 체제의 수호자')
elif 2.8<=score:
    print('일반인')
elif 2.3<=scorte:
    print('일탈을 꿈꾸는 소시민')
elif 1.75<=score:
    print('오락문화의 선구자')


#Flase로 변환되는 값
print('#if 조건문에 0넣기')
if 0:
    print('0은 True로 변환됩니다.')
else:
    print('0은 False로 변환됩니다.')
    print()


print('# if 조건문에 빈 문자열 넣기')
if "":
    print('빈 문자열은 True로 변환됩니다.')
else:
    print('빈 문자열은 False로 변환됩니다.')

print('--------------------------------------------')



#나중에 구현하려고 비워둔 구문
number=input('정수입력:')
number=int(number)

if number>0:
    pass
else:
    pass