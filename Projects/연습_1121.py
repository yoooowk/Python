# p192
#리스트 연산자
list_a=[1,2,3]
list_b=[4,5,6,7]

print('#리스트')
print('list_a:',list_a)
print('list_b:',list_b)
print()

print('리스트 기본 연산자')
print('list_a + list_b : ',list_a +list_b)
print('list_a *3 :', list_a*3)
print()

print('길이 구하기')
print('len(list_a):',len(list_a))
print('len(list_b):',len(list_b))


#리스트에 요소 추가하기
list_a = [1,2,3]

print('리스트에 요소 추가하기')
list_a.append(4)
list_b.append(8)
print(list_a)
print(list_b)

print('리스트 중간에 요소 추가하기')
list_a.insert(0,10)
list_b.insert(5,9)
print(list_a)
print(list_b)

#리스트 요소 하나 제거하기
list_a = [0,1,2,3,4,5]
print('리스트의 요소 하나 제거하기')

del list_a [1]
print('del list_a[1]:',list_a)
del list_b [2]
print('del list_b[2]:',list_b)

list_a.pop(2)
print(list_a)
list_b.pop(2)
print(list_a)

# numbers=[1,2,3,4,5,6,7,8]
# numbers[::-1]
# print(numbers)

#반복문과 리스트
array=[273,32,103,57,52]
for element in array:
    print(element)

#2차원 리스트에 반복문 한번 사용하기
list_of_list=[[1,2,3],[4,5,6,7],[8,9]]
for items in list_of_list:
    for item in items:
        print(items)


list_a=[0,1,2,3,4,5,6,7]
list_a.extend(list_a)
print(list_a)

list_a=[0,1,2,3,4,5,6,7]
list_a.append(10)
print(list_a)

list_a=[0,1,2,3,4,5,6,7]
list_a.insert(3,0)
print(list_a)

list_a=[0,1,2,3,4,5,6,7]
list_a.remove(3)
print(list_a)