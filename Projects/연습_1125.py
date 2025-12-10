#p275
#기본적인 함수
def print_3_times():
    print("안녕하세요")
    print("안녕하세요")
    print("안녕하세요")

print_3_times()

#매개변수의 기본
def print_n_times(value, n):
    for i in range(n):
        print(value)

print_n_times("안녕하세요",5)


#가변매개변수 함수
def print_n_times(n, *values):
    for i in range(n):
        for value in values:
            print(value)
        print()

print_n_times(3,"안녕하세요","즐거운","파이썬프로그램")


#기본 매개변수n=2)
def print_n_times(value,n=2):
    for i in range(n):
        print(value)

print_n_times("안녕하세용")

print('----------------------------------------------')
#기본 매개변수
def print_n_times(*values, n=2):
    for i in range(n):
        for value in values:
            print(value)
        print()

print_n_times("안안녕하세요", "즐즐거운", "파이썬 프로그래밍")

print('----------------------------------------------')
#키워드 매개변수
def print_n_times(*values, n=2):
    for i in range(n):
        for value in values:
            print(value)
            print()

print_n_times("안녕하세요","즐거운","파이썬 프로그램",n=3)


print('============================================')
#여러함수 호출형태
def test(a,b=10,c=100):
    print(a+b+c)

    #1)기본형태
    test(10,20,30)
    #2)키워드 매개변수로 모든 매개변수를 지정한 형태
    test(a=10,b=100,c=200)
    #3)키워드 매개변수로 모든 매개변수를 마구잡이로 지정한 형태
    test(c=10,a=100,b=200)
    #4)키워드 매개변수로 일부 매개변수만 지정한 형태
    test(10,c=200)


#자료없이 리턴하기
def return_test():
    print("A위치입니다.")
    return
    print("B위치입니다.")
return_test()


#자료와 함께 리턴하기
def return_test():
    return 100
value=return_test()
print(value)

#아무것도 리턴하지 않았을때의 리턴값
def return_test():
    return
value=return_test()
print(value)

#범위 내부의 정수를 모두 더하는 함수
def sum_all(start,end):
    output=0
    for i in range(start,end+1):
        output += i
    return output
print("0 to 100:", sum_all(0,100))
print("0 to 1000:", sum_all(0,1000))
print("50 to 100:", sum_all(50,100))
print("500 to 1000:", sum_all(500,100))



#기본 매개변수와 키워드 매개변수를 활용해 범위의 정수를 더하는 함수
def sum_all(start=0, end=100, step=1):
    output=0
    for i in range(start, end+1, step):
        output +=1
    return output

print("A.",sum_all(0,100,10))
print("B.",sum_all(end=100))
print("C.",sum_all(end=100, step=2))


#방정식을 파이썬 함수로 만들기
#예) f(x)=x
def f(x):
    return x
print(f(10))

#1)
def f(x):
    return 2*x+1
print(f(10))

#2)
def f(x):
    return x**2+2*x+1
print(f(10))