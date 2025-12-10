#파이썬의 표준함수 활용이 많은 15개 소개

#1. print()

#2. input()

#3. type()

#4. len() :문자열이나 리스트 등의 길이를 알려주는 기능 함수

#5. sum(): 반복 가능한 데이터의 모든 요소합을 리턴

#6. min(), max() : 최소값, 최대값 리턴

#7. abs(): 절대값
num=100
print(abs(num))

num=-100
print(abs(num))

#8. range(): 지정된 범위의 숫자들의 시퀀스를 만들어 줌
aa=range(5) #0~4
print(aa) 
for n in aa:
    print(aa)

#9. list(): 다른 형태의 iterable(반복할수있는)객체들을 모두 list 타입으로 변환


#[별외!]문자열의 연산자 +, *--->리스트도 있음
ee=[10,20,30,]+[4,5,6]
print(ee)


ee=[10]*5 #요수값 10을 5개 더 
print(ee)


ee=[1]*20 + [0]*7
print(ee)
print(len(ee))


#10.map(): 반복가능한 객체이 각 요소에 특정 함수를 적용한 결과리스트를 리턴
aaa=[10,20,30]
bbb=map(lambda n:n*2,aaa)
print(bbb) #객체값: <map object at 0x000001C819B1BB00>
print(list(bbb))

#11. filter(): 반복 가능한 객채ㅔ의 각 요서에 특정 함수의 조건값이 True인 결과요소만 뽑아서 리스트를 리턴
aaa=[10,50,47,85,60]
bbb=filter(lambda n:n>50, aaa)
print(list(bbb))


#12.sorted():반복가능한 객체의 정렬된 새로운 리스트를 반환
aaa=[40,23,78,5,63,1500,72]
bbb=sorted(aaa)
print(bbb)

ccc=sorted(aaa, reverse=True)
print(ccc)

#13. enumerate(): 순서가 있는 자료형(리스트, 튜플)에 인덱스 값을 포함하는 튜플로 리턴해주는 기능
for idx, value in enumerate(aaa):
    print(idx,value)


#14. zip():여러개의 리스트의 요소들을 병렬로 묶어서 튜플의 반복자를 만들어냄
name_list=['sam','robin','hong','park']
age_list=[20,23,28,15]
people=zip(name_list, age_list)
print(people)
print(list(people))

#튜플데이터를 사전(dictionary) 타입으로 바꿀수 있음
people=zip(name_list, age_list)
vvv=dict(people)
print(vvv)

#15. any(), all()
#any: 요수중에 하나라도 조건에 맞으면 True
limit=3
ccc=[1,3,5,6]
print(any(n<limit for n in ccc))


#all:모든요소가 조건에 맞아야 True
limit=3
ccc=[1,3,5,6]
print(all(n<limit for n in ccc))

#16. 형변환 연산자: int(), float(), str(), bool()...list(), tuple()




#파이썬의 타입 2종류
#1. 기초타입: int, float, str, bool            [데이터를 저장하는 변수]


#2. 참조타입: list, tuple, dict, set, object 등등 (위 4개 빼고 전부다..) [객체의 주소를 저장하는 변수]
aaa=[100,200,300]
bbb=aaa

print('aaa:',aaa)
print('bbb:',bbb)
print()

bbb[1]=5000
print('aaa:',aaa)


