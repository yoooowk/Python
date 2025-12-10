#tuple()----리스트와 비슷한데 요소의 값변경/엿추가/요소삭제 불가능-이뮤터블

bbb=(10,20,30)
print(bbb)
print(type(bbb))

#요소값을 사용하는 방법은 같음-인덱스번호
print(bbb[0])
print(bbb[1])
print(bbb[2])

#값변경, 요수추가, 삭제 모두 불가능...data를 바꾸는게 안되...안전하게 쓰라는..
#bbb[0]=100 #error
#bbb.append(50)....#error
for value in bbb:
    print(value+1)
print()

#특이하게 튜플생성 방법. 권장 안함
bbb=10,20,30 #파잇썬이 알아서 튜플로 만들어줌
print(bbb)
print(type(bbb))

#받대로 튜플의 요소값들을 여러개의 변수로 분리해서 대입하는것 가능(ML작업)
bbb=(10,20,30)
print(bbb[0])
print(bbb[1])

a,b,c=bbb  #요소들이 분해되서..각 변수에 대입됨
print(a)
print(b)
print(c)
print()

# z,x=(10,20,30) #error
# print(z)
# print(x)

#튜플은 원본데이터를 실수로 라도 건드리지 못하도록 할때 유용하게 사용됨