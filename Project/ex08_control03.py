# 반복문 for -- 소괄호 쓰면 에러
# 반복하는 데이터를 나열하면 그 개수를 반복. 여러개의 데이터를 가진 리스트([] 대괄호로 되어 있음.)의 데이터 만큼 반복
for n in [1,2,3,4,6,8] :
    print(n)
print()

# 반복하면서 숫자를 일일이 직접 쓰기 어려워서 반복숫자를 만들어주는 파이썬의 내장된 기능함수 존재. range()
for n in range (10): #0~9 [0부터 10전까지, 10을 포함하지 않는]
    print(n)
print()

# 시작 숫자를 5부터 하고 싶다면. 5~9까지 하고 싶으면
for n in range(5,10) :
    print(n)
print()

# 혹시 간격이 2씩 증가하고 싶다면
for n in range(0, 10, 2) :
    print(n)
print()

# 역순으로 작아지고 싶다면
for n in range(10, 0, -1) : # range(a, b, c) : 초기 숫자 a에서 b까지 c를 더해가며 반복숫자를 만들어내라
    print(n)
print()

# 3씩 감소
for n in range(10, 0, -3) : # range(a, b, c) : 초기 숫자 a에서 b까지 c를 더해가며 반복숫자를 만들어내라
    print(n)
print()

# 임시 변수 n을 이용하면 구구단 가능
dan =5
for a in range(1, 10, 1):
    print('{} x {} = {}'.format(dan, a, dan*a))
print()

# 역순 구구단
dan =5
for a in range(9, 1, -1):
    print('{} x {} = {}'.format(dan, a, dan*a))
print()


# Hello 글씨 다섯번 출력
for a in range(5): # 0~4. range 안에 하나만 있으면 마지막 숫자 전까지 
    print('Hello')
print()

# range()에 전달하는 값을 변수가 가진 변수가 가진 값으로 지정하는 것도 가능
num = 6
num = int(input())
for a in range(num) :
    print('nice')
print()

# [응용] 글자수 만큼 반복하며 'GOOD' 출력하기
word = 'MBCA'
word = 'MBCACADEMY'
for n in range(len(word)) :
    print( 'GOOD')
print()

#[별외] 사실 '문자열'은 '한글자' 여러개가 붙어서 나열되어 있는 데이터임. 마치 리스트처럼
for w in word :
    print(w)
print()

# -------------------------------

# 중첩반복문

# -- 특정 작업을 5번씩 3회 반복
for n in range(3) :
    print('세트', a)

    for b in range(5) :
        print("푸시업: ",b)
    print()
print()

# -- 특정 작업을 5번씩 3회 반복
for n in range(3) :
    print('세트', a+1) # 원래는 a가 0부터 나오기 때문에 1부터 나올수 있도록 출력값 조정

    for b in range(5) :
        print("푸시업: ",b+1)
    print()
print()

# 중첩반복문 2~9단 까지
for dan in range(2,10) :
    for n in range(1,10) :
        print(f'{dan} x {n} = {dan * n}')
    print()



# while 문 예제 활용하기
# 반복문의 실행문 영역에 print()만 사용할 수 있는 것은 아님. 어떤 코드도 사용 가능
# 사용자로 부터 정수 5개를 입력 받아서 그 수가 짝수인지 홀수인지 출력하는 프로그램


# for a in range(5) :
#     num = int(input('숫자를 입력해주세요: '))
#     if num % 2 == 0 :
#         print("짝수입니다.")
#     else :
#         print("홀수입니다.")
#     print('현재 횟수: ', a+1)
#     print()    



# a = 0
# while a < 5 :
#     num = input("숫자를 입력해주세요: ") # 키보드의 입력은 전부 문자열로 인식함. 50을 입력하면 '50'으로 인식함
#     num = int(num)

#     if num % 2 == 0 :
#         print('짝수')
#     else :
#         print('홀수')
    
#     a += 1

# print()
# print("-"*30)

# # 예2) 사용자로부터 정수를 5번 입력받아서 그 값들을 모두 더한 누적값을 출력하기


total = 0
for a in range(5) :
    num = int(input("숫자입력: "))
    total = total + num
    print('total', total)
    print('현재 횟수: ', a+1)
print("END")





# total = 0
# a = 0
# while a < 5 :
#     num = int(input('정수 입력: '))
#     total += num # 누적연산( total = total + num)
#     a +=1
# print('입력된 변수의 총합은: ', total)
# print()