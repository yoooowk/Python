#제어문--진행순서를 제어하는

#1. 조건문 if, if-else,  if-elif(else if)

#1) if
age= 15
if (age<20):
    print('미성년자군요. 시청에 주의하세요')
    print('다른 콘텐츠를 시청하세요')
    
    print('넷플릭스 입니다.')
    print()

#----------------

#2) if-else
age=25
if(age>=20):
    print('환영합니다. 문나이트 입니다.')
    print('신나게 노세요~')

    #영역안에 출력기능만 사용한것은 아님
    n=10
    n+=2
    print('n:',n)
else:
    print("꺼져!")
    print("더 커서 와~")

print()
print('-'*30)

#3) 중첩 if
age=25

if(age<20):
    print('꺼져!')

    if(age>18):
        print("뒷문으로...")
else:
    print('환영합니다. 문나이트 입니다.')

    gender='female'
    if(gender=='female'):
        print('할인해 줍니다.')
    else:
        print('정가 그대로...ㅜㅜ')

    print('필요한거 있으면"찬호 박"을 찾아주세요')
print()
print("~"*30)
print()

#4) if-elif
#예) 시험점수를 입력하면 학점(A,B,C,D,F)을 계산해서 출력해주는 프로그램
score=955
if(90<=score<=100):
    print('A학점.')
    print('아주 우수 합니다.')
else:
    if(80<=score<90):
        print('B학점.')
        print('우수 합니다')
    else:
        if(70<=score<80):
            print('C학점')
            print('준수합니다.')
        else:
            if(60<=score<70):
                print('D학점')
                print('노력하세요')
            else:
                if(0<score<60)
                    print('F학점')
                    print('너무한거아녀?')
                else:
                    print('잘못입력했습니다')
                    print('0~100점사이만 입력하세요')

score=955
if(90<=score<=100):
    print('A학점.')
    print('아주 우수 합니다.')
elif(80<=score<90):
     print('B학점.')
     print('우수 합니다.')
elif(70<=score<80):
    print('C학점.')
    print('준수 합니다.')
else:
    print('잘못입력했습니다')
print()
print('----'*20)

#5) 조건이 2개 이상인 경우가 있음 [2개이상의 변수의 조건을 묶어서 비교해야 하는 경우]--비교연산자를 묶어주는 연산자[논리연산자 and or not]
#5.1) and를 사용하는 경우 [점수가 90점이상이고 결석이 1개이하일때는 A+부여]
score=95    #점수
absent_day1=1 #결석일수
if(score>=90 and absent_day1<=1):
    print('A+학점...최우수 학생입니다')
else:
    print('최우수 학생은 아닙니다.')
print()
print('----'*20)

#5.2) or를 사용하는 경우(이벤트 당첨. 리뷰를 썻는데 특정단어(좋아요)가 포함되어 있거나, 최소 20글자 이상 성실히 작성한 리뷰)
review='오늘 신발이 도착했어요.'
review='오늘 신발이 도착했어요.완전 너무 좋아요'
review='오늘 신발이 도착했어요.이거 편안해요 만족합니다.'
if('좋아요' in review or len(review)>=20):
    print('이벤트 당첨!!')
else:
    print("탈락! 원하는 단어가 없거나 글자수가 적어요!")
print('----'*20)

#5.3) not을 사용하는 경우[필수는 아니지만..코드를 해독할때 사람이 생각하는데로 써져 있어서 선호]
#나이가 성인이 아니면...이라는 조건
age=15
if(not age>20):
    print('미성년')
else:
    print('성인')


    num=10
    if(num>=0 and num<=100):
        pass
    if(0<=num<=100):
        pass
    

    #6)조건에 사용하는 비교






    #삼항연산자 대응문법으로 처리
    max=numm1 if(num1>num2) else num2
    
    #예2) 학점 출력...을 삼항연산자로.. ternary operator
    score=85
    grade='A학점' if(score>=98) else 'B학점' if(score>=80) else 'C학점' if(score>=70) else 'D학점' if(score>=60) else 'E학점'
    print('당산의 학점은:', grade)
    print()