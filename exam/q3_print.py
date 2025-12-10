#1
print('''입력 받은 두 정수를 나누었을 때 얻게 되는 몫과 나머지를 출력하는 프로그램을 작성
해보자. 예를 들어 7과 2가 입력되면 몫으로 3, 나머지는 1이 출력되어야 한다.''')

num1 = input("첫번째 숫자> ")
num2 = input("두번째 숫자> ")

print("몫: ", int(num1) // int(num2) )
print("나머지: ", int(num1) % int(num2) )


#2
print("사용자로부터 원의 반지름을 입력받아서 면적을 계산하여 출력하는 프로그램을 작성하자.\n단, 원의 반지름(r)은 실수(float형)로 입력되며 출력도 모두 실수형으로 하여야 한다.\n면적을 계산하는 식은 다음과 같다.")
print("{:>20s}".format("3.14*r*r"))
print("-"*30)

r=input("원의 반지름: ")

print("면적: ", float(3.14*float(r)*float(r)))
#------------------------------------
# print(type(float(3.14*float(r)*float(r))))
# print(type (3.14*float(r)*float(r)))

#3
print("현재의 원화 환율을 찾아 변수에 저장하고, 달러를 키보드로 입력받으면 원화로 출력하는\n프로그램을 작성하시오")
won = 1460
dollar = input("달러: ")
print("원화 변환 : {}원".format(float(dollar) * won))

#4
print("사용자로부터 정수 3개를 입력받아서 정수 3개의 합, 평균을 구해서 출력하는 프로그램을\n작성하여 보자. 단, 평균은 소수점 이하의 숫자도 출력되도록 한다")
num1 = input("첫번째 숫자: ")
num2 = input("두번째 숫자: ")
num3 = input("세번째 숫자: ")

print(f"합: {num1} + {num2} + {num3} = {int(num1) + int(num2) + int(num3)}")
print(f"평균: ({num1} + {num2} + {num3}) / 3 =", (int(num1) + int(num2) + int(num3))/3)

#5
print("현재 시간(시, 분, 초)를 각각 정수형 변수에 입력받아 오늘 00시 00분 00초를 기준으로 \n몇 초가 흘렀는지를 계산하는 프로그램을 작성하시오.")
hour = int(input("시: "))
min = int(input("분: "))
sec = int(input("초: "))

print(hour*60**2 + min*60 + sec)

#6
print("상점에 가면 우리는 상품에 대한 돈을 내고 영수증을 받는다. 영수증에서는 10% \n부가세와 \n잔돈 등이 인쇄되어 있다. 구입한 상품의 가격과 손님한테 받은 금액을 입력하면 부가세와\n잔돈을 출력하는 프로그램을 작성하여 보자")
price = int(input("상품 가격: "))
money = int(input("받은 금액: "))
tax = int(price * 0.1)
print("-"*30)

print("받은 돈: {}".format(money))
print("상품 가격: {}".format(price))
print()

print("부가세: {}".format(tax))
print("잔돈: {}".format(money-price-tax))



# #7
print("프로그램 사용자로부터 두점의 x,y좌표를 입력받아서, 두 점이 이루는 직사각형의 \n넓이를 계산하여 출력하는 프로그램을 작성해보자. 단, 좌 상단의 x,y 좌표 값이 \n우 하단의 x, y 좌표 값보다 작다고 가정하고, 좌상단의 좌표정보를 먼저 입력 받는 \n형태로 예제를 작성해보자. 참고할 수 있는 실행예는 다음과 같다.")
print('''  좌 상단의 x 좌표 : 2
        좌 상단의 y 좌표: 4
        우 하단의 x 좌표: 4
        우 하단의 y 좌표: 8
        두 점이 이루는 직사각형의 넓이는 8입니다.''')
print("-"*30)


x1=input('좌 상단의 x 좌표 :')
y1=input('좌 상단의 y 좌표 :')
x2=input('우 하단의 x 좌표 :')
y2=input('우 하단의 y 좌표 :')

print( f'두 점이 이루는 직사각형의 넓이는 {(int(x2)-int(x1)) * (int(y2) - int(y1))}입니다' )
print()

print("="*30)
# 문자열 연산자 과제
#1
print('''두 개의 문자열 변수 s1과 s2를 사용자로부터 입력받는다.
s1과 s2 연결하고, s2를 3번 반복하는 코드를 작성하세요.''')
print()
print('''입력값 예)
s1= "Hello"
s2= "Python"
      
출력
Hello python
PythonPythonPython
''')
print("-"*30)

s1 = input("첫번째 변수: ")
s2 = input("두번째 변수: ")

print("s1=", s1)
print("s2=", s2)
print()

print("출력")
print(s1+s2)
print(s2*3)

#2 
print("""'I love Python programming'이라는 문자열에서 'Python'만 추출하여 출력하세요.""")
print('''문자열 데이터 변수 : sentence = "I love Python programming"''')

sentence = "I love Python programming"
print(sentence[7:13])