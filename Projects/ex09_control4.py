#기타제어문 break, continue :반복문을 제어하는 추가 제어문
for n in range(1,11):
    if n==5:
        break #반복문을 5전까지만 찍힘.멈춤
    print('n:',n)



for n in range(1,11):
    if n==5:
        continue #현재만 끝나고 반복은 아직 유효. 5만 건너뛰어
    print('n:',n)


print('ㅁㅁㅁ')


#무한루프 - 반복을 하되..특정조건이 되면 반복 종료
num=0
while(True):

    print('공부해')
    num+=1
    if(num==100):
        break
print()

#응용하면...특정 입력값이 들어올때까지 입력을 계속 받아라.
while(True):
    word=input('>>')
    if word=='exit':
        break

    print(word)


#while, for 중 어느것을 사용해서 반복논리를 만들것인가
#1. while: 반복횟수가 명확하지 않을때. 특정조건이 될때끼지 반복할때 사용
#2. for : 몇번 반복해 할지 예측이 명확할때 사용