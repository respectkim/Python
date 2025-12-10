# 제어문 -- 프로그램의 진행 순서를 제어하는 문법

#1. 조건문 if, if-else, if - elif

# #1) if

# age = 5
# if (age<20):
#     print('미성년자군요. 시청에 주의하세요.')
#     print('다른 콘텐츠를 시청하세요.')
#         #print('집에가세요') --> 이거는 들여쓰기 위치가 잘못돼서 에러 발생
#     # if 안에 있는 조건문을 참으로 만족하면 들여쓰기된 아래 명령문 수행
#     # 여러 명령문도 가능 단, 들여쓰기 되어야 함

# print('넷플릭스 입니다.')

# print()
# print("-"*35)

# #2) if - else
# age = 25
# if (age>=20) :
#     print('환영합니다. 문나이트입니다')
#     print('신나게 노세요')
#     # 영역 안에 출력기능만 사용 가능한 것은 아님
#     # 어떤 코드등 당연
#     # n=int(input('숫자입력: ' ))
#     n=10
#     n+=2
#     print("n:", n)
# else:
#     print('꺼져!')
#     print('너무 어려요. 다음에 오세요')


# print()
# print('-'*30)

# #3) 중첩 if
# age = 25

# if(age<20) :
#     print('꺼져!')
    
#     if(age>18):
#         print("뒷문으로 와")

# else:
#     print("환영합니다. 문나이트입니다.")

#     gender = 'ㄹㄷmale'
#     if(gender == 'female') :
#         print('할인 해줍니다')
#     else:
#         print('정가 그대로ㅜㅠ')
    
#     print('필요한 거 있으면 "찬호박"을 찾아주세요')
# print()
# print("-"*35)
# print()

# #4) if - elif
# #예) 시험점수를 입력하면 학점(A,B,C,D,F)을 계산해서 알려주는 프로그램 제작
# score = 70
# if ( 90 <= score <= 100 ) :
#     print("A 학점 입니다.")
#     print("아주 우수합니다.")
# elif ( 80 <= score < 90 ) :
#     print("B 학점 입니다.")
#     print("우수합니다.")
# elif ( 70 <= score < 80 ) :
#     print("C 학점 입니다.")
#     print("준수합니다.")
# elif ( 60 <= score < 70 ) :
#     print("D 학점 입니다.")
#     print("분발하세요.")
# elif ( 0 <= score < 60 ) :
#     print("F 학점 입니다.")
#     print("재수강입니다.")
# else:
#     print('잘못 입력했습니다.')

# print()
# print("-"*35)

# #5) 조건이 2개 이상인 경우. [2개 이상의 변수의 조건을 묶어서 비교해야 하는 경우] -- 비교연산자를 묶어 주는 연산자 논리연산자(and, or, not)
# #5.1] and를 사용하는 경우 [점수가 90점 이상이고 결석이 1개 이하일때는 A+ 부여]

# score = 95 # 점수
# absent_days = 1 # 결석 일수

# if (score >= 90 and absent_days <= 1 ) :
#     print("A+ 학점 입니다. 성실하면서 학업성적도 우수합니다. 최우수 학생입니다.")
# else:
#     print("최우수 학생은 아닙니다")
# print()
# print("-"*35)

# #5.2] or를 사용하는 경우 [이벤트 당첨. 리뷰를 썼는데 특정단어("좋아요")가 포함되어 있거나, 최소 20글자 이상 작성한 리뷰]
# review = '오늘 신발이 도착했어요.'
# review = '오늘 신발이 도착했어요. 완전 좋아요'
# review = '오늘 신발이 도착했어요. 이거 편하네요. 그리고 빨리 도착했어요. 만족합니다.'
# review = '완전 좋아요'

# if('좋아요' in review or len(review) >= 20) :
#     print('이벤트 당첨!')
# else:
#     print('탈락! 원하는 단어가 없거나 글자수가 너무 적어요')

# print()

# #5.3] not을 사용하는 경우 [필수는 아니지만 코드를 해독할때 사람이 생각하는대로 써져있어서 선호함]
# #예] '나이가 성인이 아니냐'는 조건

# age = 15
# if (age < 20) : #이렇게 해도 되지만, 이 조건은 '미성년이냐?' 라고 묻는 조건
#     print('미성년')
# else:
#     print('성인')


# if (not age > 20) : #보통 이 방법을 선호 '성인이 아니냐?'라는 의미 이므로  이 방법을 더 선호하고 있음
#     print('미성년')
# else:
#     print('성인')


# #num = 10
# # if (num >= 0 and <= 100) : # 이렇게 될 경우는 에러가 나타남. and, or, not은 이항 연산자임. 좌변 우변에 비교연산자가 나와야함

# # if (num >= 0 and num <= 100)  ==  if (0<=num<=100):: # 이 형태와 아래의 형태는 동일. 

# print()
# print("-"*30)
# print()

# #6) 조건에 사용하는 비교연산이 대부분 부등호(크다, 작다 등)만 있는 것은 아님. 같다(==)를 사용하는 조건문도 꽤 많음
# # 강아지 키우는 게임
# print("@ 강아지 키우기 @")
# print("------------------")
# print("1. 밥먹기")
# print("2. 산책하기")
# print("3. 목욕하기")
# print("------------------")


# menu = input('메뉴 선택: ')
# print()

# #메뉴선택에 따라 다른 동작
# if(menu == "1") :
#     print('아구아구 맛있다')
# elif(menu == "2") :
#     print('와우~ 신난다')
# elif(menu == "3") :
#     print('으아! 짜증!')
#     menu3 = 5555
# else :
#     print('잘못된 메뉴 번호를 입력하셨습니다.')
#     menu = input("다시 입력해주세요: ")
#     if(menu == "1") :
#         print('아구아구 맛있다')
#     elif(menu == "2") :
#         print('와우~ 신난다')
#     elif(menu == "3") :
#         print('으아! 짜증!')
#     else: 
#         print('프로그램이 종료되었습니다.')

# print()
# print('')

# 파이썬 3.10 버전에서 새로 도입된 문접 match - case == 비교연산을 가독성 좋게 해주는 문법. 변수를 조건 항에 계속해서 쓸 필요 없다.

# match menu:
#     case '1':
#         print('아구아구 맛있다')
#     case '2':
#         print('와우~ 신난다')
#     case '3' |'4' | '7' :   # 비트 연산자
#         print('으아! 짜증!')
#     case _ :
#         print('잘못된 메뉴 번호를 입력하셨습니다.')



# #7] 특이한 키워드. pass -- 미완성 작업중일때 사용하는 것'
# a=100
# if (a<100) :
#     print('aa')
# elif (a<200) :
#     # 이곳의 작업을 나중 다른 작업 후에 완료하고 싶을때 
#     pass
# elif(a<300) :
#     pass

# print('-'*30)
# print()

# #8] if문에 조건식을 쓸때 소괄호()를 생략 해도 됨
# if a<10 : 
#     print('aaa')
# else :
#     print('ggg')
# print()

# #9) 조건의 실행문이 한 줄이면, 코드도 한줄로 써도 됨(코드의 연결)
# #1] if
# age = 25
# if age > 20 : print('adult')

# #2] if - else[순서가 조금 이상]
# # 원래 모습
# number = 10
# if number%2 ==0:
#     print('짝수')
# else:
#     print('홀수')

# # one line if [순서가 이상함] 
# # 실행문A, if() else 실행문 B
# print("짝수") if number%2==0 else print("홀수")

# #3] if elif else
# menu = 1
# print("Hello") if menu == 1 else print('nice') if menu== 2 else print('good')

# 10] 삼항연산자 [ '조건문' '참 값' '거짓 값' ]. 다른 조건문에 있는 삼항연산자를 one line if문으로 대응함.

# 예] 사용자가 정수 2개를 입력해. 입력하면 그 값 중, 큰 값이 max라는 변수에 저장되도록 하고 싶음

# num1 = 10
# num2 = 5

# if num1 > num2 :
#     max = num1
# else: 
#     max = num2
# print("둘중에 큰값은? :", max)

# # 삼항연산자 대응 문법으로 처리
# max = num1 if(num1>num2) else num2


#예2 학점 출력을 삼항연산자로
score = 85
grade = 'A학점이야' if score > 90 else 'B학점이야' if score >80 else 'C학점이야' if score >70 else 'D학점이야' if score >60 else 'F학점이야'
print('당신의 학점은:', grade)


# # def aaa():
# #     return print('aaa') # return을 넣는 경우가 많을까

# # kk = aaa()

# #10) 파이썬  0과 같이 값이 없는 경우를 제외하고는 모두 참으로 함
# data = 10 # T
# data = 'aaa' # T
# data = '' # F
# data = ' ' # T
# data = [10, 20, 30] # T
# data = [0,0,0] # T
# data = [] #F
# if data:
#     print('hello')

# # 사용자가 입력해야 하는데... 안하고... 그냥 엔터. [입력된 값은 빈문자열]
# text = input('글씨를 입력하세요: ')

# # 사용자가 입력을 안했을 경우를 대응하기 위해
# if not text : # 텍스트가 없음 --> 빈문자. --> False. if는 참일경우에 하행의 명령문을 수행함. not False는 True
#     print('다시 입력해')
# else:
#     print('입력된 글씨는: ', text)

# # 조건 사용할때 주의점
# aa = 'Hello'
# n=15
# if n<10 :
#     aa = 'nice'

# print('aa: ', aa)
# print()




# #--------------------------------------------------
# n=3
# if n<10 :
#     tt= 'nice' # 이때 tt 변수는 처음 생성. n이 10보다 작은 경우에만 생성됨. 그 이외 경우(10보다 크거나 같으면) 생성되지 않음
#     print('안', tt)

# print('밖', tt) # 이 경우에는 미리 선언한 tt변수가 있으므로 tt 값이 출력됨

# #---------------------------------------------------

# n=15
# if n<10 :
#     tt= 'nice' # 그러나 이 경우 n이 10보다 크기 때문에 tt 값은 생성되지 않음. 
#     print('안', tt)

# print('밖', tt) # 따라서 이 행은 에러로 표시

# if문에서 만든 변수를 다시 사용하고 싶다면 에러가 종종 발생함. 특정 조건에서만 변수가 생성되므로
# 그 문제를 해결하기 위해 아래의 방식으로 문제를 해결

#---------------------------------------------------

tt = None # 미리 tt를 만들기. 값은 None값으로

n=15
if n<10 :
    tt= 'nice' # 이 경우 n이 10보다 크기 때문에 tt 값은 생성되지 않음. 
    print('안', tt)

print('밖', tt) # tt를 미리 만들어뒀으므로 당 행의 코드는 에러로 나타나지 않음.




print(type(tt)) # tt는 Nonetype으로 나타남
