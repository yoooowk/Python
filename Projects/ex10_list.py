#파이썬에서 대량의 데이터를 다루는 문법[list, tuple, dictionary, {set}]

#대량의 데이터를 다루는 문법이 별도로 등장한 이유 알아보기

#학생 3명의 성적 데이터를 저장..
a=70
b=80
c=90

print(a)
print(b)
print(c)

#반복문으로 해결안됨 변수이름이 서로 달라서
for a in range(3):
    print()
#총합
total=a+b+c
#이런 학생의 수가 수 많으면..

#이때 리스트 같은 대량의 데이터를 다루는 문법이 있다면..
aaa=[70,80,50,20,30,90,100]
print(aaa)
print(aaa[0])
total=0
for e in aaa:
    print(e)
    total=total+1
print()

#1. List[]---요소의 값 변경 및 추가/삭제가 가능함
aaa=[10,20,30,40] #용어: 인텍스, 요수
#리스트를 저장한 변수를 출력하면 그 안에 잇는 값들을 모두 보여줌
print(aaa)
#자료형을 확인해보기
print(type(aaa))

#요소값 개별사용 - 인덱스의 번호 사용
print(aaa[0])
print(aaa[1])
print(aaa[2])
print(aaa[3])
#print(aaa[4]) #4번은 error
print()

print('---------------------')
#요소의 갯수가 많으면 ..인덱스번호를 직적쓰기 짜증..반복문으로 처리가능(인덱스번호 자동증가되도록)
for n in range(4): #0~3
    print()

for n in range(4): #0~3
    print(aaa[n])
print()


#for문법은 대량의 데이터에서 요소를 반복적으로 뽑아오는 것임. 인덱스번호를 뽑지말고 그냥바로 aaa리스트의 요소를 뽑으면 더 간단
for e in aaa:
    print(e)
print()

print('******************')

for index, element in enumerate(aaa):
    print(index, element)
print()

for index, value in enumerate(aaa):
    print(index, value)
print()


print('******************')

#역순으로 출력하고 싶다면
for n in range(3,-1,-1):
    print(aaa[n])
print()

#역순 2번재 방법
for n in range(4): #0,1,2,3
    print(aaa[3-n]) #3,2,1,0
print()

#1~3번 방의 요소만 출력 [범위 출력]
for n in range(1,4):
    print(aaa[n])
print()

#모든 요소값들에 1을 더한 값 출력
for e in aaa:
    print(e+1)
print()


#모든요소값을 더한 종합 계산도 가능****************
#total=aaa[0]+aaa[1]......
aaa=[10,20,30,40] #용어: 인텍스, 요수
total=0

for e in aaa:
    total=total+e
print('총합:',total)
print()

print('-------------------------------')

#리스트의 요소들 중에서 가장 큰 값 출력
if aaa[0]>aaa[1] and aaa[0]>aaa[2] and aaa[0]>aaa[3]:
    m=aaa[0]
elif aaa[1]>aaa[2] and aaa[1]>aaa[3]:
    m=aaa[1]
elif aaa[2]>aaa[3]:
    m=aaa[2]
else:
    m=aaa[3]
print(m)


# 최대값 찾아내는 쉬운방법---정답1
m=aaa[0]
if m<aaa[1]: 
    m=aaa[1]
if m<aaa[2]: 
    m=aaa[2]
if m<aaa[3]: 
    m=aaa[3]
print(m)


# 최대값 찾아내는 쉬운방법---정답2
m=aaa[0]
for n in range(1,4):
    if m<aaa[n]:m=aaa[n]
print(m)


max(aaa)
print()


#요소값을 변경-인덱스 번호 사용
aaa[0]=100
print(aaa)

#요소 추가-append(), insert()
#aaa[4]=50 #error
aaa.append(50) #50을 마지막에 추가
print(aaa)


print(aaa[2])
aaa.insert(1,600)#1번 인덱스 위치에 600삽입
print(aaa)
print(aaa[2])

#요소 삭제 - remove(), del 연산자, clear()
aaa.remove(100) #100이라는 값을 가진 요소를 제거
print(aaa)

del aaa[2] #aaa[2] 2번방의 요소를 제거
print(aaa)

aaa.clear()  #모두 삭제
print(aaa)

# 요소의 갯수를 알려주는 파이썬의 내장 기능 함수. len()
print('요소개수:', len(aaa))

#요소들의 자료형이 달라도 상관없음
aaa=[10,3.14, False, 'sam']
print(aaa)

#반복문으로도 접근가능
for e in aaa:
    print(e)
print()

#리스트가 가진 유용한 여러기능 함수 소개
#1) 요소의 순서를 반대로 뒤집는 기능
aaa.reverse() #단, 원본리스트가 변경됨********파괴적, 뮤터블(mutable)(cf:이뮤터블)
print(aaa)

#reversed

#요소의 정렬
aaa=[4,15,7,2,16,4,10,4]
aaa.sort()
print(aaa)

#3) 요소중에서 특정 값의 인덱스 번호(위치) 얻어오기
idx= aaa.index(16)  #16이라는 숫자가 있는 위치 번호
print(idx)

#4)특정값이 리스트안에 있는지 여부..in연산자
print(7 in aaa)
print(70 in aaa)
print(5 not in aaa) #있지 않니?

#5) 특정값이 리스트안에 몇개인지
print(aaa.count(4),'개')

#6)특정값을 꺼내오기====원본에서 없어지는 것임
n=aaa[2]  #이건 가져와서 사용하는거고..
print(n)

n=aaa.pop(2) #2번방거를 꺼내와. 꺼내오고 없어지는 거임
print(n)
print(aaa)  #4가 하나 없어지는게 보이지

#7)서로다른 리스트를 한방에 추가하기...[리스트의 확장]
aaa=[10,20,30]
bbb=[4,5,6]

aaa.extend(bbb) #잘 안쓰는 기능임, 아래 아래 처럼 쓰면 간단하므로
print(aaa)  #+연산을 하면 리스트 확장기능이 발동함
ccc=[700,800,900] 
print(aaa+ccc) 


#-------------------------------------

#2차원 리스트--- 리스트의 요소가 또 다른 리스트 인것임
aaa=[[10,20,30],['aa','bb'],[3.14,12,300,500]]
print(aaa)
print(aaa[0])
print(aaa[0][0])
print(aaa[0][1])
print(aaa[1][1])
print(aaa[2][1])
print(aaa[2][2])

#len() 기능은 리스트의 요소개수를 알려줌
print(len(aaa))
print(len(aaa[0]))
print(len(aaa[1]))
print(len(aaa[2]))

#각 요소값들을 접근하여 사용
print(aaa[0][0])
print(aaa[0][1])
print(aaa[0][2])

print(aaa[0][0],end='\t')  #\t = tab
print(aaa[0][1],end='\t')
print(aaa[0][2],end='\t')

print(aaa[1][0],end='\t')
print(aaa[1][1],end='\t')

print(aaa[2][0],end='\t')
print(aaa[2][1],end='\t')


print()


#반복문으로 위 작업 처리
print(aaa[0][0],end='\t')  #\t = tab
print(aaa[0][1],end='\t')
print(aaa[0][2],end='\t')

#위에거 줄이기
for n in range(3): #0,1,2
    print(aaa[0][n],end='\t') 

for n in range(len(aaa[0])): #0,1,2
    print(aaa[0][n],end='\t') 

    a=len(aaa[0])
for n in range(a): #0,1,2
    print(aaa[0][n],end='\t')       

    a=len(aaa[1])
for n in range(a): #0,1
    print(aaa[1][n],end='\t')

    a=len(aaa[2])
for n in range(a): #0,1,2,3
    print(aaa[2][n],end='\t')


    #각 주을 출력하는 3개의 덩어리를 반복문으로 줄이기
for k in range(3):
        a=len(aaa[k])
for n in range(a): #0,1,2,3
    print(aaa[k][n],end='\t')
    print()

for k in range(len(aaa)):
        a=len(aaa[k])
for n in range(a): #0,1,2,3
    print(aaa[k][n],end='\t')
    print()



for row in aaa:
        for column in row:
            print(column, end='\t')
print()
print()

#-------------------------------------
# 리스트를 사용하여 여러 데이터를 다루는 예제...2개
#예1) 학생의 성적 들의 총합과 평균을 계산
score_list=[80,75,64,90,50]
total=0
for score in score_list:
    total=total+score
    print('총점:', total)
    print('평균:',total/len(score_list))
#-------------------------------------

    #예) 일주일의 온도 중에서 가장 더운날의 온도와 요일?(데이터의 순서: [월화수목금토일]
week_temperature=[15,8,16,9,7,6,10]
highest=week_temperature[0]
for temp in week_temperature:
    if highest<temp: highest=temp

print('최고온도:',highest)

idx=week_temperature.index(highest)
print(idx)

if idx==0:
    print('월요일')
elif idx==1:
    print('화요일')
elif idx==2:
    print('수요일')
elif idx==3:
    print('목요일')
elif idx==4:
    print('금요일')
elif idx==5:
    print('토요일')
elif idx==6:
    print('일요일')

#---------------------------------
week=['월요일','화요일','수요일','목요일','금요일','토요일','일요일']
print(week[idx])


#p248
# limit=10000
# i=1
# sum_value=0
# while(sum_value,limit):
#     if i==1: print(i, end=',')
#     print(1
#     sum_value =sum_value+i
#     i+=1


