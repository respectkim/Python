#2. 반복문 : while, for

#1) while
a = 0
while a < 5 :
    print('aaa') 
    # while의 조건문은 특정 조건을 만족하지 못하는 경우를 넣어주는 것
    # 이 구문은 무한 루프가 발동. 계속해서 'aaa'가 출력됨. 
    # 왜냐면 5보다 작은 값을 계속해서 가지기 때문에.
    # 그러므로 조건에 사용한 변수(제어변수) 값을 변경해야함
    a += 1 #(이는 a= a+1과 동일. a에 1을 더하는 작업)
    # 제어변수를 False(조건에 부합하지 않도록)로 만들기 위한 방법을 헤야함
print()

# while은 특정 조건에 도달하도록 반복 수행할때 많이 사용
# 예) 게임할 때 level이 있는데 10을 넘어야지만 사냥을 할 수 있는 상황
# 레벨을 높이기 위해 훈련(한 번 훈련할 때 마다 1씩 레벨이 올라감)

level = 0
while (level < 10) :
    print('훈련 해!', level)
    level += 1
print('전투 참여')


#구구단을 만들때 활용 가능 '이따 해보기'
# dan = 2
# aaa = 1
# while dan < 10 and aaa < 10 :
#     print(f'{dan} x {aaa} =', {dan} * {aaa})
#     aaa += 1
#     if aaa == 9 :
#         dan += 1
#         print(f'{dan} x {aaa} =', {dan} * {aaa})


print('END')
print()

# while문을 이용한 반복횟수는 하나의 코드만으로 결정되는 것이 아님.
# 1) 제어변수의 초기값 (level = 0)
# 2) 제어 조건 (while level <10)
# 3) 제어변수의 연산 (level = level +1)

# 예) "Hello" 라는 글씨를 화면에 5번 출력하는 프로그램을 만들어보세요

a = 0
while (a < 5) :
    print("Hello")
    a = a + 1
print()

a = 0
while (a < 10) :
    print("Hello")
    a = a + 2
print()

a = 5
while (a < 10) :
    print("Hello")
    a = a + 1
print()

a = 5
while (a > 0) :
    print("Hello")
    a = a - 1
print()

# 만약 판단이 안서면, 개발자들이 가장 많이 쓰는 것(초기값 0. 조건은 <[반복횟수], 연산은 +=1)

# 반복문의 실행문 영역에 print()만 사용할 수 있는 것은 아님. 어떤 코드도 사용 가능
# 사용자로 부터 정수 5개를 입력 받아서 그 수가 짝수인지 홀수인지 출력하는 프로그램

# a = 0
# while a < 5 :
#     num = input("숫자를 입력해주세요: ") # 키보드의 입력은 전부 문자열로 인식함. 50을 입력하면 '50'으로 인식함
#     num = int(num)

#     if num % 2 == 0 :
#         print('짝수')
#     else :
#         print('홀수')
    
#     a += 1

print()
print("-"*30)

# # 예2) 사용자로부터 정수를 5번 입력받아서 그 값들을 모두 더한 누적값을 출력하기

# total = 0
# a = 0
# while a < 5 :
#     num = int(input('정수 입력: '))
#     total += num # 누적연산( total = total + num)
#     a +=1
# print('입력된 변수의 총합은: ', total)
# print()

# 누적합의 구하는 방법을 문자열에 적용하면, 문자열을 결합하여 새로운 긴 문자열을 만드는 방법으로 활용할 수 있음
ss = ""
ss = ss+"aaa" #"aaa"
ss = ss+",bbb" #"aaa,bbb"
ss = ss+",ccc" #"aaa,bbb,ccc"
print(ss)
print()
#Q5 조건문에 이를 활용하는 문제들이 존재함

# 반복에 사용했던 제어 변수를 출력할 수 있음
n = 0
while n<5 :
    print(n)
    n+=1
print()

#이 제어 변수를 출력하는 것이 아니라, 다른 변수와의 연산도 가능
dan = 4
n = 1
while n<10 :
    print( dan, 'x', n,'=',dan * n)
    n += 1
print()

#조건식에 사용하는 값을 변수가 가진 값으로 지정하는 것도 가능
num = 6
num = int(input('숫자입력:'))
a = 0
while a<num : # (a<6)
    print('nice')
    a += 1

# () 생략 가능
a =0
while a<=10 :
    print("good")
    a +=1
