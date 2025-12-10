#1
print("저는 {} 입니다.".format('홍길동'))
print("저는 {} 입니다.".format('상진'))
print("저는 {} 입니다.".format('피자'))
#2
print("제 이름은 {}이고, 나이는{}살입니다. 제 취미는{}입니다.". format("이상진", 25, "swiming, running"))
#3
name = '철수'
age = 15
height = 165.3
is_student = True
print(name)
print(age)
print(height)
print(is_student)
#4
num1 = 10
num2 =3
print(num1, "+", num2, "=", num1 + num2)
print(num1, '-', num2, '=', num1-num2)
print(num1, '*', num2, '=', num1*num2)
print(num1, '/', num2, '=', num1/num2)
#5
country = "한국"
city = "서울"
year = 2025
print(f"{year}년에 저는 {country} {city}에 살고 있습니다.")
print(str(year) + '년에 저는' + country + ' ' + city + '에 살고 있습니다.')
print(str(year) + '년에 저는' + country + ' ' + city + '에 살고 있습니다.')
print(num1, "+", num2, "=", num1 + num2)

#6
#num1= int(input("첫번째 정수를 입력하세요"))
#num2= int(input("두번째 정수를 입력하세요"))
#print(f"{} - {} : {}")
#pritn(f"{} * {} : {}")

#7
# 1. 사용자로부터 세 개의 정수를 순서대로 입력받기
# input()으로 받은 문자열을 int()를 이용해 정수로 변환합니다.
#num1 = int(input("첫 번째 정수 num1을 입력하세요: "))
#num2 = int(input("두 번째 정수 num2를 입력하세요: "))
#num3 = int(input("세 번째 정수 num3을 입력하세요: "))

num1= 2
num2= 4
num3 = 6
print(num1 + num2 - num3)
# 2. 연산 수행 (num1 + num2 - num3)
result = num1 + num2 - num3

# 3. 결과를 요구된 형태로 출력
# f-string을 사용하여 출력 형식을 맞춥니다.
#print("-" * 30) # 구분선 출력
#print(f"입력값: {num1}, {num2}, {num3}")
#print(f"결과: {num1} + {num2} - {num3} = {result}")
#print("-" * 30)

#8
# 1. 사용자로부터 하나의 정수를 입력받습니다.
# input()으로 받은 문자열을 int()를 이용해 정수로 변환합니다.
number = int(input("정수를 입력하세요: "))
# 제곱 계산
result = number * 2
print(result)

#9
# 1. 사용자로부터 첫 번째 실수 입력받기
# input()으로 받은 문자열을 float()를 이용해 실수(Float)로 변환합니다.
num1 = float(input("첫 번째 실수를 입력하세요: "))

# 2. 사용자로부터 두 번째 실수 입력받기
num2 = float(input("두 번째 실수를 입력하세요: "))

# 3. 사칙연산 수행
addition = num1 + num2        # 덧셈
subtraction = num1 - num2     # 뺄셈
multiplication = num1 * num2  # 곱셈
# 나눗셈은 두 번째 숫자가 0이 아닐 경우에만 수행해야 오류를 방지할 수 있습니다.
if num2 != 0:
    division = num1 / num2    # 나눗셈
else:
    division = "0으로 나눌 수 없음"

# 4. 결과를 출력합니다.
print("\n--- 사칙연산 결과 ---")
print(f"입력된 두 실수: {num1}과 {num2}")
print(f"덧셈 ({num1} + {num2}): {addition}")
print(f"뺄셈 ({num1} - {num2}): {subtraction}")
print(f"곱셈 ({num1} * {num2}): {multiplication}")
print(f"나눗셈 ({num1} / {num2}): {division}")
print("-----------------------")

#10
# 1. 상수 정의
# 1마일은 1.609킬로미터입니다.
MILES_TO_KM = 1.609

# 2. 사용자로부터 마일(실수)을 입력받습니다.
# 입력받은 값을 float()를 이용해 실수형으로 변환합니다.
miles = float(input("마일을 입력하시오: "))

# 3. 킬로미터로 변환
kilometers = miles * MILES_TO_KM

# 4. 요구된 형식으로 결과 출력 (f-string 사용)
# f-string을 사용하여 변환된 결과를 깔끔하게 출력합니다.
print(f"{miles}마일은 {kilometers}킬로미터입니다.")