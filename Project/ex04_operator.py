# 연산자: 산술연산자, 비교연산자(부등호), 논리연산, 비트연산, 복합대입연산, 형변환

#1. 산술연산자
a= 10
b= 3

print( a + b )
print( a - b )
print( a * b )
print( a / b )


print( a % b ) #나머지 연산자
# 나머지 연산자는 홀짝수를 분류하는 경우에 사용됨 
# 임의의 숫자에 1의자리를 뽑아오는 경우. ex) 29958일 경우 10으로 나누면 나머지 값인 8을 출력

print( a // b ) #몫. [//]슬래쉬는 붙여서 사용해야 함

# 나눗셈의 몫, 나머지값을 한 번에 연산하여 결과를 주는 기능함수를 제공함. divmod()
x, y= divmod(a,b)
print('몫: ', x)
print('나머지: ', y)

# 부호 변경 연산자 [-]. -> 단항 연산자
c=10
print(-c)

c=-10
print(-c)

# 제곱 연산자
a= 4
print(a**2) # 4의 제곱
print(a**3) # 4의 세제곱
print(a**1/2) # 4의 제곱근
print(a**(1/2)) # 4의 제곱근 [루트]
print()
print()
print()

# 비교 연산자
a= 39
b= 4

print(a > b) #True
print(a < b) #False
print(a >= b) #True
print(a <= b) #False
print(a == b) #False
print(a != b) #True

# a 값이 특정 범위 안에 있는 여부
# a가 0~100 사이의 숫자인지?
print(0 < a < 100)
print()
# 나이가 20대 인가요?
age =25
print(20 <= age < 30)
print()


#3. 논리 연산자: and, or, not
# 하나의 변수에 대한 범위 조건이 아니라 2개 변수의 조건을 동시에 체크하는 경우도 있음
# [예] (놀이기구 탈때) 나이가 10살 이상이고 키가 150 이상인 조건만 허용
age = 15
height = 160
print(age>=10 and height >= 150) # 두 비교연산의 결과가 모두 True =인 경우만, True가 출력되는 논리연산

# 나이가 10살 미만이거나, 키가 150보다 작다면
print( age < 10 or height < 150) # 두 비교 연산의 결과 중 하나라도 True면 True로 출력

# 미성년자가 아니면 이라는 조건
age= 25
print( age>=20 ) #이렇게 해도 됨(성인이냐?)
print( not age<20 ) 

# 4. 비트 연산(사용빈도 매우 낮음, 한 번만 살펴보기) -- 연산에 사용된 피연산자를 2진수로 바꿔 비트 자리끼리 연산을 수행. 하드웨어 개발자들이 주로 사용
print( 7 & 4 ) # and 비트연산
print( 7 | 4 ) # or 비트연산
print( 7 ^ 4 ) # exclusive or 비트연산
print( 8 >> 2 ) # shift 연산. 비트를 오른쪽으로 2칸 밀기
print( 8 << 2 ) # shift 연산. 비트를 오른쪽으로 2칸 밀기
print(~10) # 0 -> 1, 1 -> 0. (단 이럴경우 숫자의 부호까지 바뀜)
print()

# 5. 복합적인 대입연산자 (산술 + 대입)
a= 10
#a 변수가 가진 값을 1 증가시켜라. 요청

a+1 # 덧셈을 하지만 그 결과가 a변수에 대입되지 않음
a= a+1 # 컴퓨터는 대입을 먼저하지 않는다. 계산을 먼저하고 난 뒤 대입을 하므로 우변을 먼저 계산하고 대입을 한다
print('a: ', a)

a= a+2 
print('a: ', a) #a 출력 값: 13

a= a+3
print('a: ', a) #a 출력 값: 16

#만약 변수 이름이 길면
character_age= 20
print("age : ", character_age)

character_age= character_age +1
print("age:", character_age)

# 변수명이 길면 2번씩 쓰는게 불편함.
character_age += 1 #(character_age에 '더해서 넣어, 1을')
print("age:", character_age)

character_age += 5 #(character_age에 '더해서 넣어, 5를')
print("age:", character_age)

character_age -= 2 #(character_age에 '빼서 넣어, 2를')
print("age:", character_age)

character_age *= 10 #(character_age에 '곱해서 넣어, 10을')
print("age:", character_age)

character_age /= 5 #(character_age에 '나눠서 넣어, 5를')
print("age:", character_age)

# 순서는 틀리면 안됨
character_age =+2 # 양수2를 변수 character_age에 넣는 것
print("age:", character_age)

character_age =-2 # 음수2를 변수 character_age에 넣는 것
print("age:", character_age)
print()

#6. 형변환 연산자[type casting]
a= '10'
print(type(a))

# print( a+3 ) #에러. 문자는 사칙연산이 안됨
#'10' -> 10으로 변환하기

a= int() #integer:정수(소수점이 없는 수)
print(type(a))
print(a+3)

a='3.14'
#print(int(a)+5.12) #에러. int는 정수형태의 문자열을 숫자로 바꾸는 함수

a = float(a)
print(a +5.12)

#str() 형변환 기능. -- 문자열로 변환

print(5+3)
print(str(5) + str(3))# 문자+문자는 문자열 결합 연산. '5' + '3' ==> '53'

#bool() : 단순히 "True" 문자열을 True 논리값으로 변환하는 것은 아님
# 파이썬은  값이 없는 것(0, "", [], None, False)을 제외하고 모두 참(True)

a = 'True'
print( type(a)) # 문자열

a = 10
print(bool(a)) # True

a = 0
print(bool(a)) #False

a = -3
print(bool(a)) # True

a = "hello"
print(bool(a)) # True

a = ""
print(bool(a)) #False

a = " "
print(bool(a)) # True

a = None
print(bool(a)) #False

a = 0.0
print(bool(a)) #False

# 나중에 조건문 if 문법을 사용할때 조건에 대해 확인할때.. 이 개념을 사용함
# 예) 엑셀파일을 읽어들여서, 그 데이터를 출력할때

print(3+5*6) # 더하기보다 곱하기를 우선
print((3+5)*6) # 소괄호로 우선순위 변경

# 사실, 아래 코드도 연산자 우선순위와 관련이 있음
num= 3+6 # 더하기를 먼저하고(1) 대입시킨다(2) 대입연산자는 모든 연산자 중 가장 후순위

print()

# 프로그램에서 사용하는 대부분의 데이터는 문자열이 많음 [이름, 제목, 메모글, 리뷰, 아이디]
# 문자열 데이터를 다루기 위한 연산자, 기능함수

# 1) 문자열 연산자 +, *, []
#1] + 결합연산자
print('aa' + 'bb')

#2] * 반복 연산자
print('aa'*3) # 'aa'를 3번 반복하여 문자열 생성
s='good'*5 # ==> "goodgoodgoodgoodgood"
print(s)
# 뺄셈, 나눗셈에 대한 문자열의 연산자는 없음

#3] [] 문자열에 인덱싱..(슬라이싱)
s='Hello world'
print(s)
# 문자열(문자가 여러개인 것)의 특정위치 글차를 뽑을 수 있음
print( s[1]) # 인덱스 번호(0번부터 시작됨)가 1번인 위치의 값을 가져옴 'e'
print( s[1:7]) # 1번부터 ~ 7번전까지... [1~6] 의 글씨 뽑아오기 
print( s[1:]) # 1번부터 ~ 끝까지
print( s[:7]) # 처음부터 ~ 7번 전까지 [0~6]
print( s[-1]) # 뒤에서 첫번째 위치
print( s[-5]) # 뒤에서 다섯번째 위치
print( s[-5:]) # 뒤에서 다섯번째 요소 글씨부터 ~~ 끝까지
print()





# 2) 문자열이 가진 유용한 기능함수들()...
#1] 문자열의 길이(글자수)를 알려주는 내장된 함수 존재 len()(length)
s = "Hello world"
print(len(s))

#2] "문자열 데이터".format() 기능 -- 특정 서식 모양을 만들어 사용하는 기능. 출력문이 아니고 문자열을 새롭게 만드는 기능
money = 100
print(money, "만원") # 콤마때문에 돈과 만원은 띄어쓰기가 됨
print("{}만원".format(money))
name= "sam"
age= 20
print("이름: {}    나이: {}".format(name, age))

aaa="{}님 반가워요".format(name)
print('만들어진 문자열', aaa)
print('글자수는', len(aaa))

#format()의 {}에 들어갈 데이터의 종류를 미리 고정할 수 있음. 코드 실수 방지!
print("{}     {}".format(10,"aaa"))
print("{:d}   {:d}".format(10,20)) #d (d: decimal 10진수[정수만 허용])
# print("{:d}   {:d}".format(10,"ㅁㅁㅁ")) #d (d: decimal 10진수[정수만 허용])
print("실수 : {:f}".format(3.14)) #float:f
#print("실수 : {:f}".format("aadd")) #error
print("문자열 : {:s}".format("nice")) #string:s

#데이터를 출력할때 표시되는 칸수를 지정할 수 있음
hour=13
min=24
sec=30
print(hour, ":", min,":", sec)

print("{}:{}:{}". format(hour, min, sec))


hour=1
min=2
sec=7
print("{}:{}:{}". format(hour, min, sec))


print("{:2d}:{:2d}:{:2d}". format(hour, min, sec)) # 두자리로 표시되게끔하기 위한 출력

print("{:02d}:{:02d}:{:02d}". format(hour, min, sec)) # 두자리 중 첫 자리는 영으로 표시되는 출력


#정수일때.. 칸수를 지정하는 법
print("[{}]".format(100))
print("[{:5d}]".format(100))
print("[{:5d}]".format(100))
print("[{:05d}]".format(100))
#print("[{:15d}]".format(100))#에러. 빈칸을 채우는 숫자는 0밖에 안됨

# 부호를 표시하고 싶다면 'd' 앞에 '+' 붙이기
print("[{:d}]".format(30))
print("[{:+d}]".format(30))
print("[{:+d}]".format(-30))

#부호가 표시되는 영역을 비워놓고 싶다면
print("[{: d}]".format(30))
print("[{: d}]".format(-30))

#부호를 칸의 왼쪽 끝으로 배치하기. 부호를 숫자와 분리하고 싶으면
print("[{:=+8d}]".format(30))
print("[{:=+8d}]".format(-30))


#실수일때... 칸수를 지정
print("{}".format(3.14))
print("{:f}".format(3.14)) #float을 쓰면({:f}) 무조건 소수점 아래 6자리까지 출력됨
print("{:10f}".format(3.14)) # 10칸의 자리에서 3.14를 집어넣는 출력

#소수점 아래의 칸수를 지정
print("[{:10.2f}]".format(3.14)) # 전체 10칸 중 소수점 2자리까지 나타날 수 있도록
print("[{:.2f}]".format(3.14)) # 전체 칸 없이 소수점 밑으로만 2칸 이 나타날 수 있도록

# 정수를 소수점으로 표시하기
print("{:f}".format(100))
print("{:.1f}".format(100))
# print("{:d}".format(100)) #에러

#소수점이 필요하면 찍고, 아니면 찍지 않았으면 좋겠다면, 정수인지 실수인지 모를때
print("{:g}".format(100))
print("{:g}".format(3.14))


#문자열일때...방법

print("이것은 [{}]입니다".format('aaa'))
print("이것은 [{:s}]입니다".format('aaa'))
print("이것은 [{:10s}]입니다".format('aaa')) 
print("이것은 [{:>10s}]입니다".format('aaa'))  # 글씨는 원래 좌측정렬임. 글씨를 남은공간의 오른쪽으로 배치

#진법 표시
print( "{:d}".format(10)) #10진수 - decimal
print( "{:o}".format(10)) #8진수
print( "{:x}".format(10)) #16진수
print( "{:b}".format(10)) #2진수

#파이썬 코드로 2진수, 8진수, 16진수를 표기해보기
print("[{:d}]".format(0o10)) #8진수 표기법 0o
print("[{:d}]".format(0x10)) #16진수 표기법 0o
print("[{:d}]".format(0b10)) #2진수 표기법 0o
