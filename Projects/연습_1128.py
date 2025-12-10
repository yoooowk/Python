#06 예외처리

#조건문으로 예외 처리하기
user_input_a=input("정수입력>")

if user_input_a.isdigit():
    number_input_a=int(user_input_a)

    print("원의 반지름:",number_input_a)
    print("원의 둘레:",2*3.14*number_input_a)
    print("원의 넓이:",3.14*number_input_a*number_input_a)
else:
    print("정수를 입력하지 않았습니다.")
print()


# try , except 구문으로 예외를 처리합니다.
try:
    number_input_a=int(input("정수입력:"))
    
    print("원의 반지름:", number_input_a)
    print("원의 둘레:",2*3.14*number_input_a)
    print("원의 넓이:",3.14*number_input_a*number_input_a)
except:
    print("무언가 잘못되었습니다.")
print()


#숫자로 변환되는 것들만 리스트에 넣기
list_input_a=["52","273","32","스파이","103"]
list_number=[]
for item in list_input_a:
    try:
        float(item)
        list_number.append(item)
    except:
        pass

    print("{}내부에 있는 숫자는".format(list_input_a))
    print("{}입니다.".format(list_number))
print()


#try except else 구문
try:
    number_input_a=int(input("정수입력:"))
except:
    print("정수를 입력하지 않았습니다.")
else:
    print("원의 반지름:",number_input_a)
    print("원의 둘레:",3.14*number_input_a)
    print("원의 넓이",3.14*number_input_a*number_input_a)
print('=====================================')
print()


#finally 구문
try:
    number_input_a=int(input("정수입력:"))

    print("원의 반지름:",number_input_a)
    print("원의 둘레:",3.14*number_input_a)
    print("원의 넓이:",3.14*number_input_a*number_input_a)

except:
    print("정수를 입력하지 않았습니다.")
else:
    print("예외가 발생하지 않았습니다")
finally:
    print("일단 프로그램이 어떻게든 끝이 났습니다.")
print('****************************************')
print()


#파일이 제대로 닫혔는지 확인하기
try:
    file=open('aaa.txt','w')
    file.close()

except:
    print('오류가 발생했습니다.')
print('#파일이 제대로 닫혔는지 확인하기')
print('file.closed:',True)
print('----------------------------------')
print()


#파일처리 중간에 예외발생
try:
    file=open('aaa.txt','w')
    예외. 발생해라 #일부러 예외를 발생시킴
    file.close()

except:
    print('오류가 발생했습니다.')
    
    print('파일이 제대로 닫혓는지 확인하기')
    print('file.closed:',file.closed)
print()

#p407
#random 모듈
import random
print('#random 모듈')

print('-random():', random.random())

print('-uniform(10,20):', random.uniform(10,20))

print('-randrange(10):',random.randrange(10))

print('-choice([1,2,3,4,5]):', random.choice([1,2,3,4,5]))

print('-shuffle([1,2,3,4,5]):', random.shuffle([1,2,3,4,5]))

print('-sample([1,2,3,4,5],k=2):',random.sample([1,2,3,4,5],k=2))



#sys 모듈