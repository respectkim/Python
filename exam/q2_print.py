#1
print(f"안녕하세요! 저는 {"민수"}입니다.")
print(f"좋아하는 음식은 {"피자"}입니다.")
print()
print()

#2
name = "홍길동"
age = 32
hobby = "수영"

print(f"제 이름은 {name}이고, 나이는 {age}살입니다.")
print(f"제 취미는 {hobby}입니다.")

#3
name = '철수'
age = 15
height = 165.3
is_student = True

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

#4
num1 = 10
num2 = 3

print("덧셈 결과: ", num1 + num2)
print("뺄셈 결과: ", num1 - num2)
print("곱셈 결과: ", num1 * num2)
print("나눗셈 결과: ", num1 / num2)

# #5
country = '한국'
city ='서울'
year = 2025

# print(str(year) + "에 저는 " + country + city + "에 살고 있습니다.")
print(f"{year}에 저는 {country} {city}에 살고 있습니다.")


print()

#6
print("-"*30)
print("원하는 두개의 정수를 입력받아 두 수의 뺄셈과 곱셈의 결과를 출력하는 프로그램입니다.")
print()

num1= input("첫번째 숫자 >")
num2= input("두번째 숫자 >")

print("뺄셈", int(num1) - int(num2))
print("곱셈", int(num1) * int(num2))

print()

#7
print("-"*30)
print("프로그램 사용자로부터 세 개의 정수 num1, num2, num3를 순서대로 입력받은 후에, \n다음 연산의 결과를 출력하는 프로그램을 작성해보자.(입력문은 세번 사용)")
print("num1*num2+num3")
print("단, 입력 받은 세 개의 정수가 2,4,6이라면 다음의 형태로 출력을 해야 한다.")
print("2*4+6=14")
print("-"*30)

num1 = input("첫번째 숫자> ")
num2 = input("두번째 숫자> ")
num3 = input("세번째 숫자> ")


print(f"{num1}*{num2}+{num3}={int(num1)*int(num2)+int(num3)}") # 이것으로 정리

# #8
print("-"*30)
print("하나의 정수를 입력 받아서, 그 수의 제곱의 결과를 출력하는 프로그램을 작성해보자. \n예를 들어서 5가 입력되면 25가 출력되어야 한다.")
number = input("정수 입력: ")
print(int(number)**2)



#9
print("프로그램 사용자로부터 두 개의 실수를 입력 받아서 2개의 변수를 저장하자. \n그리고 두 변수의 사칙연산 결과를 출력해보자")
x = float(input("첫번째 숫자: "))
y = float(input("두번째 숫자: "))

print("덧셈 ", x + y)
print("뺄셈 ", x - y)
print("곱셈 ", x * y)
print("나눗셈 ", x / y)

#10
print('''마일을 킬로미터로 변환하는 프로그램을 작성하자. 1마일은 1.609킬로미터와 같다.
      실행되는 입출력의 모양은 아래와 같이 만들어보자. [예시의 입력값 10은 사용자의 입력값
      임''')
print()
print(''' 마일을 입력하시오: 10
 10마일은 16.09킬로미터입니다.''')
print("-"*30)

mile = input()

print('마일을 입력하시오:', mile)
print(f'{mile}마일은 {int(mile)*1.609}킬로미터입니다.')

