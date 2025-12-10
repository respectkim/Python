# 변수 학습
# 변수란, 데이터를 저장하는 메모리 상의 공간

# 숫자 100을 저장하는 변수를 만드려면 그 값이 무엇인지 의미하는 이름으로 변수명(영문자)을 작성해야함. 
# 등호[=]는 대입 연산자. 좌변은 변수 // 우변은 대입하고자 하는 값 cf. 양쪽이 같다는 의미의 표시는 등호 두개[==]

number = 100 # 이렇게 값을 갖고 있는 영문자(number)를 만들면 이를 변수라고 부름

print(number) # 변수의 이름을 쓰면 그 안의 값이 출력됨
print("number") # 이는 number라는 이름의 변수를 출력하는 것이 아니라 'number'라는 글씨(문자열) 데이터를 출력하는 것임

print(number) # 변수명을 한 번 더 사용해도 그 값이 여전히 잘 출력됨. 여러번 출력됨
print(3+5)
print(number+100)
print(number+number)
print(number*number) # 제곱 연산. print(number**2) 이와 값이 동일
print()
print()

# 변수에 값을 대입할 때, 값이 아니라 식을 쓰면 그 결과가 대입됨
number=30+50
print(number)
print()
print()

# 변수는 한 번에 1개의 값만 가질 수 있음
# 그렇기에 다른 값을 대입하면 이전에 갖고 있던 값은 없어짐
number= 20
print(number)
print()
print()

# [=]는 등호 연산이 아님. 파이썬에서 [=]는 오른쪽 값을 왼쪽변수에 대입하는 대입연산자임
# 200 = number #error
print()

#-------------------------

# 변수의 이름을 정하는 규칙
#1. 영문자 사용(대소문자 구분) - 가급적 소문자로만. (글자수 제한은 없음)
#2. 숫자 사용 가능. 단, 첫글자는 안됨. ex) number1(O), 3number(X)
#3. 특수문자는 오직 언더바(_)만 허용. (띄어쓰기도 안됨)

#+. 가급적 변수 이름은 그 값이 어떤 값인지 알수있는 의미를 가진 영문자를 사용할 것을 권장함

# [이름, 나이, 성별, 집 주소, 회사 주소, 성인여부]

name = "김종경"
age = 32
gender = "male"
home_address = "seoul" # 두 단어 이상을 사용하여 변수명을 지정해야 하는 경우 다수. 두 단어 이상이 있다면 구분자를 추가하여야 함
company_address = "incheon"
is_adult= True # True / False 를 묻는 변수명일때 'is_'로 시작하는 변수명으로 하는 것이 관습. 이는 '성인이냐'를 묻는 변수임

# 언더바로 구분하는 표기법을 [스네이크 표기법(snake case)]이라고 부름
# 다른 유명한 표기법이 2개 더 존재함
# 낙타표기법(camel case) : homeAddress[파이썬을 제외한 다른 모든 프로그램 언어들의 표기법]
# 쌍봉낙타표기법(pascal case) : HomeAddress[클래스라는 문법 이름을 정할때 사용됨.(파이썬에서도 사용)] 
# 변수 이름을쓸때 한 단어여도 첫 글자가 대문자라면 파스칼 표기법임 ex) Home, Math

# 파이썬에서 [변수, 함수]는 '(소문자로 된)스네이크 표기법', [클래스]는 '파스칼 표기법' 사용을 권장함

# 가끔 의미를 나타내는 영단어를 모를 수 있음. ex) 구구단의 '단'
# 모를 때는 소리나는대로 알파벳 사용 ex) 구구단의 단은 'dan'

# 영문자를 권장하지만 한글 사용은 가능
나이= 30
print(나이)
#원래 파이썬은 한글이름을 식별자로 사용하면 에러임
#파이썬 3버전 이상의 인터프리터(통역가)가 알아서 알파벳으로 변경해서 작동함

#-------------------------------------------

# 데이터를 저장하는 공간을 '변수'라고 부르는 이유
# 가지고 있는 값을 변경할 수 있다는 것을 강조하기 위해
100 # 이것은 언제나 100임. [이런 값을 '리터럴 literal 상수'라고 부름]

# 변수는 값이 변경될 수 있다는 것을 의미함.
number= 200
print(number)

# 변수는 한 번에 한개만 가질 수 있기 때문에 다른 값을 저장하고 싶다면 새로운 변수를 만들어서 저장해야 함
# [10,20] 2개의 숫자를 저장하려면 변수 1개를 사용해야 함
number1= 10
number2= 20

#변수끼리 연산도 가능
print(number1)
print(number1+5)
print(number1+number2)
print()

#연산에 사용한 데이터도 보여주고 싶다면 [여러개의 데이터 출력방식]을 활용
print(number1, number2, number1+number2)
print()

# 연산기호(특수문자 + =)도 화면에 같이 보여주고 싶다면
print(number1, "+", number2, "=", number1 + number2)

# 어제 복습. 여러개 출력을 편하게 하기 위해 "".format() 기능 사용
print("{} + {} = {}".format(number1, number2, number1+number2))

# 더 새로운 문법. f-string
print(f"{number1} + {number2} = {number1 + number2}")

# 당연히 값이 없는 변수는 에러 error
# number3 # 이것은 변수를 만든 것이 아님. 
# print(number3)

#----------------------------------

print()

# 변수는 데이터를 저장하는 것
# 데이터는 숫자만 있는 것은 아님. 이름, 로그인 여부 등 많은 종류의 데이터들이 존재
# 이 종류들을 파이썬은 구분하여 사용함. 이 종류를 파이썬에서는 Data Type(자료형)이라고 부름

# 파이썬은 여러 종류의 데이터를 구분하여 명칭을 정리하였음
# 이 명칭을 이해하는 것은 앞으로 매우 중요함
#1. 기본 자료형: 숫자(int(정수), float(소숫점이 있는 숫자)), 문자(열) str(string), 논리값(bool)
#2. 배열 자료형: list, tuple, dictionary, [set]
#3. 값이 없는 자료형: None
#4. 개발자가 만드는 자료형: [class 라는 문법을 통해 설계]

# 파이썬은 각 데이터의 자료형을 알려주는 기능(function, 함수)가 내장되어있음. [type]
print(type(100)) # 정수(integer)
print(type(3.14)) # 실수(floating)
print(type('hello')) # 문자열
print(type("hello")) # 문자열
print(type(True)) # 논리값(bool)
print(type(3+5)) # 식의 결과 자료형
print(type(3>5)) # 식의 결과 자료형

# 파이썬의 변수는 어떤 자료형이든 저장이 가능함

a=10
print(a)

b=5.26
print(b)

c=False
print(c)

d=4>1
print(d)

e="sam"
print(e)

# 변수가 가진 자료형을 출력해보기
print(type(number))
print()
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print()
print("----------------------------------")

# C, Java, Kotlin과 같은 컴파일 언어들은 별수를 만들때 저장할 수있는 값의 자료형이 고정되어 있음[정적 타입 언어]
# Python, JavaScript와 같은 인터프리터 언어들은 변수에 저장하는 값의 자료형이 달라도 모두 저장됨.[동적 타입 언어]

# data 라는 이름의 변수를 선언(만들다)
data= 10
print(data)
print(type(data))

data=3.14
print(data)
print(type(data))

data=False
print(data)
print(type(data))

data='robin'
print(data)
print(type(data))

# 변수에 자료형을 바꿔가며 업데이트 하는것은 별로 좋지 않은 습관
# 숫자형 자료를 문자형, 논리형 등으로 바꾸는 것은 권장하지 않음


# data= robin

robin=1000
data= robin
print(data)
print(type(data))

data="100"
print(data)
print(type(data))


#그렇기에
# print(data+20) #error -- 문자와 숫자는 덧셈이 안됨

# 그럼에도 산술적인 덧셈을 하고 싶다면, "100" --> 100로 변환을 요청
# 파이썬은 문자열을 숫자로 변환해주는 기능함수가 존재함
# print(data +20) #error
# print(int(data)+20)

# data = 'nice'
# print(data + 30) # error
# print(int(data)+20) # error. 숫자모양의 문자열이 아니면 int로 바꿀 수 없음

data="125 11"
#print(int(data)-10) # error. 공백도 문자열이기에 int로 바꿀 수 없음

data="3.145"
# print(int(data)-10) # error. 소숫점이 있는 문자도 에러로 나타남. int는 정수만 사용되는 것

print(float(data)-10) 

#float은 정수 숫자모양도 변환가능
data= "1000"
print(float(data))

# 나머지 기본자료형.. str(), bool()

# [+] 연산은 숫자일땐 산술 연산
print(10+20)

#문자열에 +연산을 하면 두 문자열이 결합된 하나의 문자열로 바뀜 "ㅁㅁㅁ"+"ㄲㄱ"="ㅁㅁㅁㄲㄱ"
print("10+20"+"sdk") # 이때 [+]는 결합연산자로 부름

# [+]는 [,]와 다른 부분이 띄어쓰기가 없이 붙여져서 출력됨

# "aaa10"으로 표기하고 싶으면
num=10
# print("aaa"+ num) # 에러. 문자와 숫자는 [+] 기호 사용 불가

print("aaa"+ str(num)) # num에 해당하는 10은 숫자이므로 [+] 사용은 불가하므로 str() 함수를 활용해서 사용 가능. 이것은 숫자를 문자열로 바꾸는 함수

num=3.25
print("bbb" + str(num))

#값이 없음을 논리값으로 변환하고 싶을때 bool을 사용
#'값이 없음'이라는 개념은 파이썬에서 0
print(bool(0))
print(bool(1))
print(bool(2))
print(bool(3))
print(bool(4))
print(bool("aaa"))
print(bool(""))

aaa=None 
print(aaa)
print(type(aaa))


#변수의 효용성
# 결국, 프로그램이 실행될때마다 그 값이 바뀔수 있는 것은 변수를 만들어 사용

#예) 사용자의 나이를 보여주는 프로그램 만들기
print('당신의 나이는', 20)
# 이렇게 20이라는 숫자를 바로 쓰면 이건 언제나 20. 이는 상수

age=20
print('당신의 나이는', age)


age=30
print('당신의 나이는', age)
print("-"*35)
print()

# 이렇게 숫자를 직접 개발자가 대입하면 그 값이 나옴..
# 이것은 사용자의 데이터가 아님

# 그래서 사용자가 본인의 데이터를 키보드를 통해 입력하도록
# 파이썬에서 키보드 입력을 받아주는 기능함수가 존재함 input()

# 사용자의 나이를 저장

# 기존. age= 값

# age= input('당신의 나이를 입력하세요: ')
# print('입력받은 나이:', age)

# name= input('당신의 이름을 입력하세요: ')
# print('이름: ', name)

#숫자, 문자열 모두 잘 받아짐. 그래서 특별히 더 이상 볼게 없어보이지만.
# 아주 중요한 특징. input()기능은 키보드의 모든 입력은 데이터의 모양과 상관없이 '문자열'이라고 생각함

#print(10+"20") 에러

# age= input('나이 : ') # age 변수에 입력된 값은 숫자 키보드를 눌러도 문자열로 입력됨. 
# print('당신의 나이보다 5살 많은 나이는 :', int(age)+5) 

# 소숫점 숫자 입력받아 연산해보기
# average= input('평균을 입력하세요: ')
# print('평균값: ', average)

# average= input('평균을 입력하세요: ')
# print('평균값: ', average+5)# 에러.

# 소숫점 숫자 입력받아 연산해보기
# average= input('평균을 입력하세요: ')
# print('평균값: ', float(average)+1.5)

#예) 사용자로부터 '정수' 2개를 입력받아서 덧셈해주는 프로그램 만들기


print("원하는 정수를 입력해서 더하는 프로그램입니다.: ")
num1= input('숫자1 입력: ')
num2= input('숫자2 입력: ')

print(num1, num2)

print("덧셈 결과: ", int(num1) + int(num2))

num3= int(num1) + int(num2)
print("덧셈 결과 :", num3)
print()



print("-"*30)
#예2) 사용자로부터 원하는 구구단의 단수를 입력받아 그 단의 구구단을 출력하는 프로그램 만들기

# print("원하는 구구단을 출력해주는 프로그램 입니다.")
# print()

# # dan="20"
# # dan=int(dan) #"20" --> 20 
# # 연산을 하면서 대입하는 것이 아니기 때문에 int(dan)을 먼저 계산하고 변수 dan에 대입하는 것임
# print()

# dan=input('단수입력: ')
# dan=int(dan)

# print("{} x {} = {}".format(dan, 1, dan*1))
# print("{} x {} = {}".format(dan, 2, dan*2))
# print("{} x {} = {}".format(dan, 3, dan*3))
# print("{} x {} = {}".format(dan, 4, dan*4))
# print("{} x {} = {}".format(dan, 5, dan*5))
# print("{} x {} = {}".format(dan, 6, dan*6))
# print("{} x {} = {}".format(dan, 7, dan*7))
# print("{} x {} = {}".format(dan, 8, dan*8))
# print("{} x {} = {}".format(dan, 9, dan*9))


#-----------------------------------------------
# 파이썬 언어만의 특이한 문법, 여러개의 값을 여러개의 변수에 한줄에 차례대로 대입하기
a, b = 10, 20
print(a, b)

name, age = "sam", 30
print(name, age)

# 당연히 변수와 값의 갯수가 동일해야 함
# n1, n2 = 100 # --> error

# 단, 변수는 1개인데 값은 여러개 대입하면 에러가 나지 않음
aa= 10, 20, 30
print(aa) # tuple 이라는 타입의 값
print(type(aa))
print(aa[0])
print(aa[1])
print(aa[2])

