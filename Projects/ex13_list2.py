#리스트를 생성하는 특별한 문법이 존재[리스트내포 list comprehensions] 
#반복문으로 리스트의 요소를 만들때 한줄로 간결하게 만들수 있는 문법

#



#1]기존방식대로 반복문으로 리스트 생성
aaa=[] #빈배열

for n in range(1,10): #1~9까지
    aaa.append(n)

print(aaa)


bbb=[n for n in range(1,10)]
print(bbb)

ccc=[n*10 for n in range(1,10)]
print(ccc)

ddd=[n**2 for n in range(1,10)]
print(ddd)

#추가.. 문법) 기존 리스트의 값중 특정조건을 통화한 값만으로 새로운 리스트를 만들수 잇음
scores=[70,80,95,42,68,73,57,84]
#60점 미만을 걸러내고 새로운 리스트 생성할때

# eee=[]
# for score in scores:
#     if score>=60: 
#         eee.append(score)

eee=[score for score in scores if score>=60] #실제 데이터분석이나 ML작업할때 필터링위해 자주 활용되는 문법
print(eee)


#사용자의 입력된 숫자만큼 빈 리스트의 요소를 만들기
num=int(input('개수:')) #단 리스트의 초기값은 0으로
ggg=[0 for n in range(num)]
print(ggg)


#가장 쉽게 순차적인 값을 가지는 리스트 생성하는 방법. 리스트를 만들어주는 함수 list()
hhh=[1,2,3,4,5]
for v in hhh:
    print(v)

for v in [1,2,3,4,5]:
    print(v)

for v in range(1,6):
    print(v)

hhh=[1,2,3,4,5]
print(hhh)

ggg=range(1,6)
print(ggg)


kkk=list(range(1,6))
print(kkk)


print('------------------------------')

#-----------------------------------------
print()


#리스틀 다루는 파이썬의 내장된 함수들...
#1] 리스트, 튜플의 요소들 중 최소값 최대값 합계를 구해주는 함수*************
score_list=[40,100,85,72,64,23,5,18]
print('최소값:', min(score_list))
print('최대값:', max(score_list))
print('총합):', sum(score_list))
print('평균:', sum(score_list)/len(score_list))


#딕셔너리는? key를 계산함...
aaa={'a':10,'b':20,'c':30}
print(min(aaa))
print(max(aaa))




#2] 리스트나 튜플의 for 반복할때 인덱스 번호와 값을 동시에 주는 함수**************
aaa=['sam','robin','hong','park']
for value in aaa:
    print(value)
print()


for idx, value in enumerate(aaa):
    print(idx, ":", value)
print()





#3] 요소의 순서를 뒤바꾸는 함수 reversed() -----원본data변경되지않고 뒤바뀐 새로운 배열을 리턴해줌
aaa=[10,20,30,40,50]
bbb=reversed(aaa) #aaa리스트의 요소 위치를 바꾸어 새로운 리스트를 만들어주는 녀석(객체)을 줌. 마치 range같은 
print(aaa)
print(bbb)
#range처럼 반복문을 사용하면 ...뒤바뀐 요소를 줌

for v in bbb:
    print(v)

#for문 사용이 싫다면 리스트로 만들기
ccc=list(reversed(aaa))
print(ccc)

#혼동되기 쉬운 리스트의 기능함수..
aaa.reverse() #리스트의 기능임..이것은 원본리스트의 순서 바뀜
print(aaa)

#파이선 3번전 이상에서 완전 도입된 {set:집합} 자료형
aaa={10,20,30,40,40,20,50} #중복된 값을 저장되지 않게끔(햄버거 세트메뉴 햄버거만 2개주면 안되니). 순서대로 저장되지도 않음
print(aaa)


for v in aaa:
    print(v)

bbb=[10,203,50,50]
ccc=set(bbb)
print(ccc)

#set의 주요연산자..(과제에 나오니 ..검색으로 해결)
#합집합: | 또는.union()
#교집합: & 또는 .intersection()

#두집합(set)안에 요소들 중 