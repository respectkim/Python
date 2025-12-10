# #1 
# print("*"*30)
# print("Q1")
# num = int(input('정수 입력 : '))

# if num > 0 :
#     print('|num|:', num)
# else:
#     print('|num|:', num)

# #2
# print("*"*30)
# print("Q2")
# num1 = int(input('정수 입력 : '))
# num2 = int(input('정수 입력 : '))

# if num1 < num2 :
#     print(num1)
# elif num1 > num2 :
#     print(num2)
# else:
#     print(num1)

#3 
print("*"*30)
print("Q3")
a = int(input('정수 입력 : '))
b = int(input('정수 입력 : '))
c = int(input('정수 입력 : '))

max = a

if max < b :
    max = b
if max < c :
    max = c

print(max)

# if a >= b >= c :
#     max = a
# elif a >= c >= b :
#     max = a
# elif b >= a >= c :
#     max = b
# elif b >= c >= a :
#     max = b
# elif c >= a >= b :
#     max = c
# elif c >= b >= a :
#     max = c
# print(max)

#4
# print("*"*30)
# print("Q4")
# num1 = int(input('정수입력: '))
# num2 = int(input('정수입력: '))

# if num1 > num2 :
#     print("출력 결과", num1 - num2)
# else :
#     print("출력 결과", num2 - num1)

# #5
# print("*"*30)
# print("Q5")

# num1 = int(input('정수입력: '))
# num2 = int(input('정수입력: '))

# gap = num1 - num2 if num1 > num2 else num2 - num1
# print('두수의 차이', gap)

# #6
# print("*"*30)
# print("Q6")
# saved_id = "python"
# saved_pw = "1234"

# input_id = input("id를 입력하세요: ")
# input_pw = input("pw를 입력하세요: ")

# if saved_id == input_id and saved_pw == input_pw :
#     print('로그인 성공')
# else:
#     print('로그인 실패')

# #7
# print("*"*30)
# print("Q7")
# num = int(input('정수입력: '))
# if 0 <= num < 50 :
#     print('낮음')
# elif 50 <= num < 80 :
#     print('보통')
# elif 80 <= num < 100 :
#     print('높음')
# else:
#     print('범위를 벗어남')

# #8
# word = input('문자입력: ')
# if 'error' in word.lower() :
#     print('오류 포함')
# else:
#     print('정상')

#9
num1 = int(input('정수 입력: '))
num2 = int(input('정수 입력: '))
num3 = int(input('정수 입력: '))

#9-1
m = num1
if m < num2 : m=num2
if m < num3 : m=num3

#9-2
total = num1 + num2 + num3
mean = total/3 
print('평균', mean)

#9-3
if mean >= 70 :
    print('통과')
else:
    print('불합격')

#9-4
if total%3 == 0 :
    print("정수평균: ", mean)
else :
    print("실수평균: ", mean)









# print는 반환하는 값이 None이다. 조건문에는 적합하지 않음 아래 코드는 에러.
# if print(type(mean)) == 'int' :
#    print("정수평균: ", mean)
# elif print(type(mean)) == 'float' :
#    print("실수평균: ", mean)


