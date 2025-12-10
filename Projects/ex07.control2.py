#2. 반복문: while, for

#1) while
# a=10
# while(a<5):
#     print('aaa')

# print('END')


# a=0
# if(a<5):
#     print('aaa')

# print('END')


# a=0
# while(a<5):
#     print('aaa')
#    #조건에 사용한 변수값을 변경
# print('END')
#멈추게하려면: ctrl+c


# a=0
# while(a<5):
#     print('aaa')
#     #조건에 사용한 변수(제어변수)의 값을 변경해보기
#     a=a+1 #a+=1

# print('END')

# #특정한 조건에 도달할때 까지 반복수행해야할때 많이 사용함
# #ex)게임할때 level10을 넘어야 사냥을 갈수 있다고 할때 한번훈련할때 마다 1씩 레벨이 업되는..

# level=0
# while(level<10):
#     print('훈련!! 레벨업!!',level)
#     level=level+1

# print('전투참여')
# print('END')
# print()


#while문을 이용한 반복의 횟수는 하나의 코드만으로 결정되지않음
#1)제어변수 초기값, 2)제어조건, 3)제어변수의 연산을 모두고려하여 결정

#"hello"라는 글씨를 화면에 5번 출력하는 프로그램을 만들어보세요(방법은 여러가지라고)
# a=0
# while(a<5):
#     print('Hello')
#     a+=1
# print()


# a=5
# while(a>0):
#     print('nice')
#     a-=1
# print()



# a=5
# while(a<10):
#     print('good')
#     a+=1
# print()

#만약 판단이 안서면...1) 초기값 0, 2)조건은 <횟수, 3)연산은+=1(1씩증가)

#반복문의 실행문 영역에 print()만 사용할수있는 것은 아님. 어떤 코드도 가능함

#예1)사용자로 부터 정수를 5번 입력받으면서 짝수/홀수 인지를 출력해주는 프로그램

# a=0
# while(a<5):
#     num=input('숫자입력:')
#     num=int(num)   #'50'=>50

#     if num%2==0:
#         print('짝수')
#     else:
#         print('홀수')

#     a+=1

# print()

# #예2) 사용자로 부터 정수를 5번 입력받으면서, 그 값들을 모두 더한 누적값을 출력하기
# total=0
# a=0

# while(a<5):
#     num=int(input('숫자입력:'))
#     total=total+num  #누적연산
#     a+=1

#     print('입력된 정수의 총합은:',total)
#     print()

# #누적합의 구하는 방법을 문자열에 적용하면.. 문자열을 결합하여 새로운 긴 문자열을 만드는 방법으로 활용 할수 있다.
# ss=""
# ss=ss+"aaa"  #"aaa"
# ss=ss+"bbb"  #"aaabbb"
# ss=ss+"ccc"  #"aaabbbccc"
# print(ss)
# print()
#Q5 조건문에 이를 이용해야하는 문제들이 존재함

#반복에 사용했던 제어변수를 출력할수도 있음
# n=0
# while(n<5):
#     print(n)
#     n+=1
# print()

# #이 제어변수를 다른 변수와의 연산에 사용
# dan=4
# n=1
# while(n<10):
#     print(dan,"X",n, '=',dan*n)
#     n+=1

#조건식에 사용하는 값을 변수가 가진 값으로 지정하는 것도 가능
# num=6
# num=input('반복하고 원하는 숫자를 입력:')
# a=0
# while(a<num):
#     print('nice')
#     a+=1
#     print()s

# # ()는 생략할수 있다
# a=0
# while  a<10:
#     print('good')
#     a+=2





#예1)사용자로 부터 정수를 5번 입력받으면서 짝수/홀수 인지를 출력해주는 프로그램s
for a in range(5):
    num=int(input('정수입력'))
    if num%2==0:
        print('짝수')
    else:
        print('홀수')



#예2)사용자로 부터 정수를 5번 입력받으면서 그 값들을 모두 더한 누적값을 출력하자.
total=0
for a in range(5):
    num=int(input(f"{a+1}번째 정수입력:"))
    total=total+num 
    print("누적값:",total)
