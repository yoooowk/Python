# dictionary {}---리스트 처럼 요소의 추가/삭제/변경 모두 가능[단. 인덱스번호 대신에 원하는 '식별자'로 요소를 구별함]

#{key:value, key:value, ......}
ccc={'name':'sam', 'age':20, 'address':'seoul'}
print(ccc)
print(type(ccc))

#요소개별값을 사용----'식별자' key 사용
print(ccc['name'])
print(ccc['age'])
print(ccc['address'])

#요소값 변경
ccc['age']=25
print(ccc)
#요소추가
ccc['email']='yoowk@daum.net'
print(ccc)

#요소 제거
del ccc['email']
print(ccc)

#요소 모두 삭제
ccc.clear()
print(ccc)

print('========================================================')

#in연산자 이용하여 ---값을 찾는게 아니라 식별자를 찾아서 그 안의 값에 접근해야함
ccc={'name':'sam', 'age':20, 'address':'seoul'}
if 'name' in ccc: #name이라는 식별자가 존재하는가?
    print('name:',ccc['name'])

#만약 존재하지 않은 식별자를 사용하면 에러가 남
#print(ccc['tel']) #error

#에러가 걱정이라면....in 연산자로 검사 또한 번거로움
#그래서 특정 식별자의 값을 []로 접근하지 않고 값을 얻어주는 기능함수 get()활용
value=ccc.get('address')
print(value)

value=ccc.get('tel') #없는 key를 사용하면 None  ....다운 방지효과
print(value)
print()

#반복문으로 딕셔너리의 요소값을 접근해보기
#range()는 불가능..
for a in ccc: #요소값이 아니라 식별자 key가 뽑아짐
    print(a)

for key in ccc:
    print(ccc[key])
print()

print('---------------------------------------------------')
for key in ccc:
    print(key, ":", ccc[key])
print()


print('========================================================')
#딕셔너리의(key, value)튜플쌍을 가지고 있는 item이라는 녀석으로 for
items=ccc.items()
print(items)

for item in ccc.items():
    print(item)
    key, value=item
    print(key, value)
print()

for key, value in ccc.items():
    print(key, value)
print()