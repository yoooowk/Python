# p252

# #reversed 함수
# list_a=[1,2,3,4,5]
# list_reversed=reversed(list_a)

# print('#reversed()함수')
# print('reversed([1,2,3,4,5]):',list_reversed)
# print('list(reversed([1,2,3,4,5])):',list(list_reversed))
# print()

# print('#reversed() 함수와 반복문')
# print('for i in reversed([1,2,3,4,5]):')
# for i in reversed(list_a):
#     print('-',i)


# #enumerate()함수와 리스트
# example_list=['요소A','요수B','요소C']
# print('단순출력')
# print(example_list)
# print()

# print('enumerate()함수 적용 출력')
# print(enumerate(example_list))

# print('list()함수로 강제 변환 출력')
# print((list(enumerate(example_list))))
# print()

# print('반복문과 조합하기')
# for i, value in enumerate(example_list):
#     print('{}번째 요소는 {}입니다.'.format(i,value))


# #딕셔너리의 item()함수와 반복문
# example_dictionary={'키A':'값A','키B':'값B','키C':'값C'}

# print('딕셔너리의 item()함수')
# print('item():',example_dictionary.items())
# print()

# print('딕셔너리의 item()함수와 반복문 조합하기')
# for key, element in example_dictionary.items():
#     print('dictionary[{}]={}'.format(key,element))

# #반복문을 사용한 리스트 생성
# array=[]

# for i in range(0,20,2):
#     array.append(i*i)
#     print(array)


# #리스트 안에 for문을 사용하기
# arry=[i*i for i in range(0,20,2)]
# print(array)

# #조건을 활용한 리스트 내포
# array=['사과','자두','초콜릿','바나나','체리']
# output=[fruit for fruit in array if fruit !='초콜릿']
# print(output)


# #if조건문과 여러줄 문자열(1)
# number=int(input('정수입력:'))

# if number %2 ==0:
#     print("""\
#           입력한 문자열은 {}입니다.
#           {}는(은) 짝수입니다""".format(number,number))
# else:
#     print("""\
#           입력한 문자열은 {}입니다.
#           {}는(은) 홀수입니다.""".format(number,number))
    

# #if조건문과 여러줄 문자열(2)
# number=int(input('정수입력:'))

# if number %2==0:
#     print("""입력한 문자열은 {}입니다.
# {}는(은) 짝수입니다.""".format(number,number))
# else:
#     print("""입력한 문자열은 {}입니다.
# {}는)은) 홀수입니다.""".format(number,number))
    

# #if조건문과 긴 문자열
# number=int(input('정수입력:'))

# if number %2==0:
#     print("""입력한 문자열은 {}입니다.\n {}는(은) 짝수입니다.""".format(number,number))
# else:
#     print("""입력한 문자열은 {}입니다. \n{}는)은) 홀수입니다.""".format(number,number))


# #괄호로 문자열 연결하기
# test=(
#     '이렿게 입력해도'
#     '하나의 문자열로 연결되어'
#     '생성됩니다.'
# )
# print('test:', test)
# print('type(test):',type(test))


# #여러줄 문자열과 if구문을 조합했을때의 문제 해결
# number=int(input('정수입력:'))

# if number%2==0:
#     print((
#         '입력한 문자열은 {}입니다.\n'
#         '{}는 짝수입니다.'
#     ).format(number,number))
# else:
#     print((
#         '입력한 문자열은 {}입니다.\n'
#         '{}는 홀수입니다.'
#     ).format(number,number))


# #여러줄 문자열과 if구문을 조합했을때의 문제 해결
# number=int(input('정수입력:'))

# if number %2==0:
#     print('\n'.join(['입력한 문자열은 {}입니다.','{}는 짝수입니다.']).format(number,number))
# else: 
#     print('\n'.join(['입력한 문자열은 {}입니다.','{}는 홀수입니다.']).format(number,number))


# #reversed()함수와 이터레이터
# numbers=[1,2,3,4,5,6]
# r_num=reversed(numbers)

# print('reversed_numbers:',r_num)
# print(next(r_num))
# print(next(r_num))
# print(next(r_num))
# print(next(r_num))
# print(next(r_num))


# #1)숫자의 종류
# array=[1,2,3,4,1,2,3,1,4,1,2,3]
# counter={}


# #2)


# #)문제1
# nums=[]
# for i in range(5):
#     n=int(input(f"{i+1}번째 정수압력:"))
#     nums.append(n)

# print('입력돤 정수들:', nums)
# print('최소값:', min(nums))
# print('최대값:', max(nums))
# print('총합:', sum(nums))
# print('평균:', sum(nums)/len(nums))

# #)문제2
# count=int(input('몇개의 문자열을 입력하실까요?:'))
# strings=[]
# for i in range(count):
#     text=input(f"{i+1}번째 문자열의 입력:")
#     strings.append(text)
#     print('\n저장된 문자열들:')
#     for s in strings:
#         print(s)


#)문제3
# score_list=[]
# num=int(input('학생의 수를 입력하세요:'))

# for i in range(num):
#     while True:
#         score=float(input(f"{i+1}번째 학생 점수 입력(0~100):"))
#         if 0<=score<=100:
#          score_list.append(score)
#          break
#         else:
#             print('점수는 0~100사이만 가능합니다. 다시입력하세요')
#     print('평균:', sum(score_list)/len(score_list))



#)문제4
list1=[10,20,30,40,50]
list2=[1,2,3,4,5]

list2_reverse=list2[::-1]
list3=[]
for i in range(5):
   list3.append(list1[i]+list2_reverse[i])
   print(list3)




#)문제5
scores=[85,90,78,92,68]
sorted_scores=sorted(scores)

print('평균:', sum(scores)/len(scores))
print('최대값:', max(scores))
print('최소값:', min(scores))

print('원본:',scores)
print('오름차순정렬',sorted_scores)
e=[]
for score in scores:
   if score>=80:
      e.append(scores)
      e=[score for score in scores if score>=80]
print(e)
for i in range(len(scores)):
   scores[i] +=5

print('5점씩 올린 리스트:',scores)


#)문제7
#아래의 딕셔너리를 사용하여 전화번호부를 관리합니다.
phone_book = {
    "홍길동": "010-1234-5678",
    "김철수": "010-9876-5432",
    "이영희": "010-5555-6666"
}

#1.전화번호를 추가하시오
name = input("추가할 이름 입력: ")
number = input("전화번호 입력: ")
phone_book[name] = number
print("추가 완료! 현재 전화번호부:", phone_book)


#2.전화번호를 수정하시오
name= input("수정할 이름을 입력:")
if name in phone_book:
   number = input("새 전화번호 입력:")
   phone_book[name] = number
   print("수정 완료! 현재 전화번호부:", phone_book)
else:
   print(name,"님은 현재 전화번호부에 없습니다.")


#3.전화번호를 삭제하시오
name= input("삭제할 이름을 입력:")
if name in phone_book:
   del phone_book[name]
   print("삭제 완료! 현재 전화번호부:", phone_book)
else:
   print(name,"님은 현재 전화번호부에 없습니다.")


#4. 모든 이름과 전화번호를 출력하시오
print("모든이름:")
for name in phone_book.keys():
   print(name)
print("전화번호:")
for number in phone_book.values():
   print(number)


#5. 모든 이름과 전화번호를 출력하시오
print("모든이름과 전화번호:")
for name, number in phone_book.items():
   print(f"{name}:{number}")