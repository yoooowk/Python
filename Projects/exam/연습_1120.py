#교과서 연습문제
#chapter 04-3
a=range(0,10)
print(list(a))

a=range(0,10+1)
print(list(a))

n=10
a=range(0,n//2)
print(list(a))

#for 반복문과 범위를 함께 조합해서 사용
for a in range(5):
    print(str(a)+"=반복변수")
    print()
print('-------------------------')
for a in range(0,5):
    print(str(a)+"=반복변수")
    print()


#리스트와 범위를 조합해서 사용하기
array=[1,2,3,4,5]
for a in range(len(array)):
    print("{}번째 반복:{}".format(a,array[a]))


#반대로 반복하기(1)
for a in range(4,0-1,-1):
    print("현재반복변수:{}".format(a))


#반대로 반복하기(2)
for a in reversed(range(5)):
    print("현재반복변:{}".format(a))


#반복문으로 피라미드 만들기
output=""

for a in range(1,10):
    for b in range(0,a):
        output +="*"
    output +="\n"

    print(output)


#무한반복
# while True:
#     print(".",end="")



#while 반복문을 for반복문처럼 사용하기
i=0
while i <10:
    print("{}번째 반복입니다.".format(i))
    i+=1

#해당하는 값 모두 제거하기
list_test=[1,2,1,2]
value=2

while value in list_test:
    list_test.remove(value)

print(list_test)


#5초 동안 반복하기
import time

number=0

target_tick=time.time()+5
while time.time()<target_tick:
    number+=1
print("5초동안 {}번 반복했습니다.".format(number))