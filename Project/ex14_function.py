# 함수 (function, 기능) : 특정 기능을 수행하는 코드를 모아놓은 코드영역
# 예) 로그인 함수 생성(== 로그인 기능 코드들 생성). 회원가입 함수(==회원가입 코드 작성), max함수(==최대값을 구해주는 기능코드들)

# [특정 기능을 작성한 코드 영역을 필요할때마다 언제든 호출(call)하여 그 코드영역이 실행되도록...]

# 파이썬 함수의 종류
# [1] 파이썬 표준(내장)함수: 이미 파이썬 시스템에서 만들어 내장해놓은 함수. [print(), input(), len()]
# [2] 외부함수: 기존 개발자 또는 업체들에서 만들어 라이브러리로 제공하는 함수. 
#   - 내장되어 있지 않아서 그냥 사용 불가능.
#   - 대신 그 모듈(함수들을 가진 폴더)을 파일에 삽입(import)하여 불러서 사용함. [import datetime]
# [3] 개발자(사용자) 정의 함수(==오늘 수업)

# 코드가 쓰여있는 영역. 이를 구분하기 위해 보통 함수의 이름을 영어 동사형으로 작성(동사 v)
# 함수 이름(식별자) 옆에 소괄호()가 반드시 있어야함. 이를 통해 변수와 구별함
# age <== 변수
# login() <== 함수

#1. 함수 정의 문법 def [define]

def show() :
    print('show funcion')
    #코드 영역에 여러줄 코드 가능
    print('good')

# 함수를 정의했다고 해서 함수가 실행되는 것은 아님. 함수를 사용하겠다고 호출해야함. 그래야 그 영역의 코드들이 실행됨
print('함수 호출 연습')
# 함수 호출 문법(function call)
show()
# 필요할때 언제든 다시 함수를 호출할 수 있음. 그럼 그 코드영역이 다시 실행됨
show()
print()

# 함수 호출할때 마다 같은 글씨만 출력되는 기능은 효용성이 약함. 내가 전달한 값을 출력해주는 기능이 필요한 경우도 있음

#2. 함수 만들때 값을 전달받는 함수 만들기
def show_name(name) : # name처럼 소괄호 안에 전달된 값을 받기 위한 변수를 '매개변수'(파라미터(parameter))라고 부름
    print('welcome', name) 

# 함수를 호출하면서 매개변수의 값을 전달
show_name('sam')
show_name('robin')
print()

# 매개변수는 여러개일수도 있음
def output(a, b) :
    print('a:', a)
    print('b:', b)

#함수 호출하면서 값 전달
output(10, 20)
output(100, 200)

# 주의점. 함수호출할때 매개변수의 개수만큼 값을 줘야함
# output(1000) # 에러
# output(1000, 2000, 3000) # 에러
# 결국 파라미터 개수만큼 반드시 값을 전달해야함. 안하면 에러
# 경우에 따라서는 값 전달하면 그 값을 보여주고, 아니면 기본값을 보여줘
print()
print()

# 3. 함수의 파라미터의 default value 지정 가능
# 기본값 지정 문법

def display(a=1, b=2) : # a는 기본값으로 1을, b는 기본값으로 2. 기존에 대입연산자로 a, b에 기본값이 설정되어 있음
    print('a의 값:', a)
    print('b의 값:', b)

display(100, 200)
display(100) # a=100, b=기본값. a에 해당하는 값에 새로운 값을 대입했으므로 a는 값변경, b는 기본값으로 출력
display() # a,b 기본값

# 근데, 값 하나를 b에게 주려고 할때 [ML 함수들 사용할때 꽤 많이 사용함]
display(b=100)
display(a=100, b=120)

def display2 (a, b=2) :
    print(a, b)
print()
#display2() # 에러
display2(10) # a에만 대입됨
display2(10, 20) # a=10, b=20
display2(111,b=1222)
display2('밍래',779)
display("종경",22)
display(14.2, 472.1)

display('14', 472.1)

# 기능을 만들다보면 전달값이 몇개인지 특정하기 어려움 경우도 있음.
# 예) 전달받은 모든 값 출력. 모든 값 덧셈(총합) 구하기
# 해결방법 1) 여러개의 값을 받기 위해 리스트로 받기

def cal_total(number_list):
    print('전달받은 값의 총합: ', sum(number_list))

cal_total([10,20,30])
# cal_total(10,20,30,4,5,6,7,7,8,8,9,111) # 에러

#4. 매개변수의 길이가 가변적인 파라미터(variable length argument[가변파라미터])
def nice( *values ) : # 보기에는 그냥 변수 하나로 보이지만, 사실 내부에서는 리스트로 만들어버림
    print('전달받은 값의 개수: ', len(values))
    for v in values:
        print(v)
nice()
nice(10)
nice(10,20)
print()


# 표준 내장 함수 중에서 가변 파라미터를 사용하는 함수
aaa = [10, 20, 30]
m = max(aaa)
print(m)

m=max(40, 204, 1940, 58,10995)
print(m)


print()

# 함수를 정의할때 유의할점. 같은 이름의 함수를 또 정의하면? 덮어쓰기
def aaa():
    print('aaa function')

aaa()

def aaa() :
    print('다시 만든 aaa funtion')

aaa()

def aaa(num) :
    print('aaa num', num)

aaa('아')
# aaa() # 에러: 파이썬은 같은이름의 함수를 정의하면 덮어쓰기가 됨. 가장 마지막에 덮어쓴 함수는 aaa()에 값을 넣어야 하는데, 
#       - 빈공간으로 되어 있으므로 에러가 나타남

# 그래서 주의. 나는 모든 내장함수의 이름을 외우지 못함
# 하필, 내장함수와 같은 이름의 함수를 만드는 경우가 있음

# 변수이름도 식별자여서 내장함수와 이름이 동일한 변수명으로 할 경우 변수명으로 내장함수가 덮어지기도 함



print()

# 함수의 호출문이 함수 정의보다 먼저 되면 안됨!

# gg() # error

def gg():
    print('gggg')

gg()
print()
#----------------------------------------------
# 5. 리턴을 해주는 함수. -- 함수안에 print()로 출력만 하는게 아니라, 연산결과, 함수를 호출하는 쪽으로 되돌려주는 문법 return
def aaa ():
    return 10 # 10이라는 값을 호출하는 쪽으로 돌려주는 기능함수

num = aaa() #함수의 실행결과인 return값 10을 받으려면 = 대입연산자로만 받을 수 있음
print(num)


num2= aaa()
print(num2)
print(aaa())
print()


#'hello'라는 문자열을 리턴해주는 기능
def bbb() :
    return 'hello'

s = bbb()
print(bbb())
print(s)

#리턴받는 모습을 처음 보는 것이 아님. 내장함수(input()) 사용할때
# num1 = input()
# m = max(10,20,40,60)

# 매번 같은 값만 리턴되면 효용가치가 떨어지는 기능임
# 2개의 정수를 전달하면 덧셈의 결과를 계산해서 리턴해주는 기능(함수)
def add(a,b) :
    x = a+b
    return x
    

num = add(1,5)
print(num)

# return을 할때, 값 없이 사용하는 것도 가능함
def ccc() :
    print('ccc function')
    return # 이글자를 만나면 되돌아가라고 하는 것이어서, 이 함수의 코드영역이 종료되는 것을 의미함
    print('zzzz') # 여긴 실행안됨

ccc()


def ddd(n) : 
    # 음수면 출력 안되도록 금지
    if n < 0 :
        print('음수는 출력이 금지됩니다.')
        return # 어떤 기능의 특정 조건은 하지마라는 상황에서 사용됨. return
    print(n)

ddd(10)
ddd(-10)


print()

#만약 실수로 리턴 값이 없는 함수에 실행 결과를 대입받으면 None 출력됨

def eee() :
    print('eeee!!!')

x = eee()
print(x) # 이럴경우 값이 None으로 나타남. 리턴 값이 없는 함수이므로
print()

# 리턴 값은 원래 1개만 가능함. 그런데 파이썬은 여러개를 해도 에러가 아님
def fff() :
    print('ffff~~~')
    return 10,20,30

a,b,c = fff()
print(a)
print(b)
print(c)

def ggg() :
    print('ggggggggggg')
    return 100, 20,3909

#a,b,c,d = ggg()
a,b,c = ggg()
a = ggg() # 리턴값을 자동 튜플로
print(a)

n =(10, 230)
print(n[0])
print(n[1])


a,b = n 
print(a)
print(b)

def hhh() :
    return ['sam', 'robin', 'hong']

name_list = hhh()
print(name_list)
print(len(name_list)) #--> 3으로 출력. hhh의 요소가 sam, robin, hong 3개 이므로
print(len(name_list[0])) #--> 3으로 출력. 'sam'의 글자수 3개
print(len(name_list[1]))
print(len(name_list[2]))


#리턴된 리스트 1개를 분해하여 요소별로 변수에 바로 대임
name1, name2, name3 = hhh()
print(name1.upper)
print(name2.upper)
print(name3.upper)

print()

# [별외] 지역 변수(local variable), 전역 변수(global variable)에 대한 이해
def mmm () :
    age = 20 # 지역변수 = 함수 안에서 처음 만들어진 변수 : 이 지역안에서만 인식 가능
    print("나이", age)

mmm()
# 함수의 지역변수는 밖에서 사용 불가능
#print('밖', age) #error

# 함수 밖에 만든 변수는 전역변수
name = '밖'
def nnn():
    # 함수 안에서 변수값을 변경하려는 코드를 쓰면 새로운 지역변수 생성문법으로 인식함
    name = 'kim' # 새로운 지역변수를 만들었다고 생각함
    print('함수 안: ', name) # 밖에서 만든 변수(전역변수)를 사용할 수 있음

nnn()

print('함수 밖: ', name) # 여기서도 전역변수 name 사용가능
print()

# 그래서 함수 안에서 전역변수의 값을 변경하고 싶다면. 내가 사용하는 변수가 전역변수임을 명시적으로 알려줘야 함.
def ttt ():
    #name = 'aaa'
    global name # 이 함수 안에서 name 함수는 밖에있는 전역변수를 사용할 것이라고 명시
    name= 'lee'
    print('함수 안: ', name)

ttt()
print('함수 밖: ', name)