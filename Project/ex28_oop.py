# OOP (Object Oriented Programming) - 객체 지향 프로그래밍
# 객체 지향을 위한 중요한 용어: class(클래스), object(객체)

# 왜 class, object가 등장했는지 필요성

# 예) 학생의 성적을 분석하고 관리하는 서비스 개발
# 학생의 [이름, 국어, 영어, 수학, 평균] 데이터 저장

# 값을 저장해야 하니 변수라는 것이 필요
name = 'sam'
kor = 80
eng = 70
math = 90
aver = 80.0

# 학생 1의 값을 출력
print(name, kor, eng, math, aver)
print()

# 두번째 학생이 있다면
name2 = 'robin'
kor2 = 50
eng2 = 90
math2 = 70
aver2 = (kor2 + eng2 + math2) / 3

print(name2, kor2, eng2, math2, aver2)
print()

# 만약 이런 학생이 10, 100 명이면 변수명을 만드는 것도 어려워짐.
# 또한 개별 변수가 너무 많음. 그래서 다른 학생의 데이터를 사용하는 실수도 나타날 수 있음
# 하나의 변수에 학생 한 명의 데이터들(이름, 국어, 영어, 수학)을 묶어서 가지고 있으면 관리가 더 용이할 것
# 여러개의 데이터를 묶어서 관리, 저장하는 타입[리스트], (튜플), {딕셔너리}
# 먼저 리스트로 묶어보기
aaa = ['sam', 70, 80, 90, 80.0]
bbb = ['robin', 40, 50, 60, 50.0]

print(aaa)
print(bbb)

# 학생의 성적을 분석하기 위해 두명의 학생 성적중에서 국어성적만 뽑아서 출력

print('학생1의 국어성적: ', aaa[1])
print('학생2의 국어성적: ', bbb[1])
print()

# 데이터 추출이 가능하지만, '수학'을 찾으려면 몇번일지 인덱스 번호이기 때문에 정확하게 식별이 어렵고 불편함
# 차라리 bbb['수학'] 처럼 요소값의 의미를 알수있는 식별자를 사용해서 가독성을 높이는 방법

# key : value 쌍으로 데이터를 저장하는 dictionary 사용
ccc = {'name':'sam', 'kor':70, 'eng':80, 'math':90} 
ccc['aver'] = (ccc['kor'] + ccc['eng'] + ccc['math'])/3
print(ccc)
print('학생 수학 :', ccc['math']) # 수학 성적을 뽑을 때 식별자를 이용하니까 가독성이 좋음
print()

# 또 다른 학생의 데이터를 저장
ddd = {'name':'robin', 'kor':70} # 식별자를 계속 쓰는게 짜증
print('-'*30)

# 딕셔너리를 이용하면 식별은 좋지만 학생데이터를 만들때 마다 같은 이름의 식별자를 지속적으로 작성해야함. 불편함
# 그래서 새로운 타입의 변수를 만들수 있다면
# [이름, 국어, 영어, 수학, 평균]을 한번에 저장할 수 있는 변수가 있다면 더 편하게 사용 가능
# 즉, 큰 상자 같은 것이 있다면 좋겠지만 파이썬은 위 다섯개의 데이터를 저장하는 타입이 없음

# 그래서 개발자가 이런 큰 박스의 모양을 설계하여 사용할 수 있도록 제공되는 문법
# 똑같은 모양의 변수들을 마치 딕셔너리처럼 묶어서 필요할때마다 만들어주는 문법
# 이를 class(설계도)와 object(설계도로 만든 제품. 객체)라고 부름

# class : 연관있는 데이터(변수)와 기능(함수)를 묶어놓은 설계도
# object : class 설계도를 기반으로 실제 메모리에 만들어진 제품

# 학생의 [이름, 국어, 영어, 수학, 평균] 변수를 하나의 그룹으로(class) 묶는다고 설계하기. 파이썬 시스템에 이렇게 묶을거라고 알려주는 문법(설계도)
# class 이름 명명규칙 : 변수 식별자 규칙과 유사함. 표기법은 스네이크 표기법이 아니라 단어의 첫글자를 대문자로쓰는 파스칼 표기법을 권장
class Student:
    # 변수 5개를 사용하겠다고 미리 설계. 단 변수도 초기화가 필요하듯 클래스 묶음도 초기화 과정이 필요함
    # 이 class로 제품(객체, object)을 만들때 자동으로 처음 실행되는 특별한 영역(함수)가 존재함(생성자 함수라고 부름)
    def __init__(self):
        print('Student 설계도(class)로 객체가 생성되었습니다.')
        # 이 제품이 갖고 있을 값을 저장할 변수를 이 곳에서 선언하면 이 생성자 함수 안에서만 사용하는 지역변수가 됨
        # 변수명을 그냥 쓰면 안되고 이 클래스 본인 것이라고 말하면서 선언해야 함(변수 앞에 'self.'을 같이 작성)
        # 클래스 영역 안에서 본인 것이라는 인식하는 키워드 존재. 그게 이 함수의 파라미터로 된 self임
        # 이 클래스의 소속임을 표현하는 self로 만들어진 변수를 멤버 변수라고 함
        self.name = 'sam'
        self.kor = 0
        self.eng = 0
        self.math = 0
        self.aver = 0.0
    
    # 멤버 변수 값을 알아서 출력해주는 기능함수를 정의 가능 -- 멤버 함수라고 부름(다른 용어로 메소드)
    def show(self) :# - 파이썬의 클래스 영역 안에서 멤버변수를 지칭하려면 반드시 self와 함께 해야해서 무조건 함수 파라미터 안에 self가 있어야함  
        print('이름:', self.name)
        print('국어:', self.kor)
        print('영어:', self.eng)
        print('수학:', self.math)
        print('평균:', self.aver)
        # print('평균:', (self.kor + self.eng + self.math)/3)
        print()
    
    # 멤버변수에 값을 대입해주는 기능함수 - 대입할 값을 함수의 파라미터로 받아서 멤버변수에 대입
    def set_members(self, name, kor, eng, math) :
        self.name= name
        self.kor= kor
        self.eng= eng
        self.math= math
        self.aver = (kor+eng+math)/3



# class는 설계도면 아직 제품(객체)이 아니므로 class를 설계했다고 해서 그 안에 있는 코드가 실행되지 않음(마치 함수를 정의해놓은 것과 비슷)

# Student 이름을 가진 class(설계도)를 기반으로 제품(객체) 만들기
# 개체 생성 문법 (함수 호출문과 유사) : 클래스명()
Student() #객체가 생성되며 __init__()함수 영역이 실행됨. 이때 이 제품안에 5개 변수가 만들어짐

# 같은 설계도로 또 다른 제품(객체)를 생성할 수 있음.이때 이 제품안에 5개 변수가 만들어짐
Student()

# 객체(5개의 변수를 한 번에 가진 녀석)를 만들었으면 이제 사용해야 하는데 이 객체를 제어하는 변수가 없으면 사용불가 
print('이름:', Student)
# 마치 리스트를 만들고 변수에 대입을 안한 상황


# 객체를 사용하려면 변수에 대입해야함
stu1 = Student() # stu1이라는 변수를 이용하여 Student 설계도로 만든 객체를 제어할 수 있음.
# print(stu1) # stu1이라는 참조 변수가 참조하고 있는 실제 Student 객체의 위치(메모리 주소)를 출력
# stu1의 참조하는 Student 객체 안에 있는 변수를 사용하기. 이때 사용하는 것이 [.] 연산자(접근 연산자. 그 객체 안을 파고 들어가는 연산자)
print('이름 :', stu1.name)
print('국어 :', stu1.kor)
print('영어 :', stu1.eng)
print('수학 :', stu1.math)

# 객체 안에 있는 작은 변수(멤버 변수)들의 값을 대입할 때 리스트처럼 한 번에 넣는 것은 불가능
stu1.kor = 70
stu1.eng = 80
stu1.math = 90
stu1.aver = (stu1.kor + stu1.eng + stu1.math) / 3
print()
print('이름 :', stu1.name)
print('국어 :', stu1.kor)
print('영어 :', stu1.eng)
print('수학 :', stu1.math)
print('평균 :', stu1.aver)
print()

# 두번째 학생을 만들어야 한다면 변수 5개를 만들어야 하지만, Student라는 큰 덩어리를 설계했으니
# Student 덩어리 객체를 하나 만들면 안에 멤버로 5개 변수가 한 번에 만들어짐

stu2 = Student()
stu2.name = 'robin'
stu2.kor = 40
stu2.eng = 50
stu2.math = 60
stu2.aver = (stu2.kor + stu2.eng + stu2.math) / 3

# 멤버변수 값 출력
print('이름 :', stu2.name)
print('국어 :', stu2.kor)
print('영어 :', stu2.eng)
print('수학 :', stu2.math)
print('평균 :', stu2.aver)
print()

# 이런식이면 새로운 학생 만들고 출력할때마다 저 멤버값 코드를 매번 작성하는 것이 매우 번거로움
# 그래서 이 객체에게 본인의 멤버 변수값을 출력해주는 기능이 있으면 더 편하지 않을까
# stu2.출력해줘() 기능함수가 있다면
# stu1.출력해줘()

# 그래서 파이썬의 클래스 영역 안에 함수도 미리 만들어놓을 수 있음. show()

# 세번째 학생 
stu3 = Student()
stu3.name = 'hong'
stu3.kor = 70
stu3.eng = 75
stu3.math = 80
stu3.aver = (stu3.kor + stu3.eng + stu3.math) / 3

stu3.show()
stu2.show()
stu1.show()
print('-'*35)

stu4=Student()
# 객체를 만들고 그 멤버변수에 값을 대입할때 멤버변수 하나에 한줄씩 대입하는 것이 번거러움
# 전달할 값을 한 번에 넣어주는 기능이 있다면 편하지 않을까
# stu4 = 입력해줘('kim', 50, 10, 39) # 평균까지 알아서 계산하여 대입해주면 최고
# Student 클래스를 설계할 때 입력기능도 같이 설계

stu4.set_members('kim', 50, 60, 70)
stu4.show()


stu5 = Student()
stu5.set_members('lee', 10, 20, 30)
stu5.show()

stu6 = Student()
stu6.set_members('park', 100, 30, 50)
stu6.show()

# 가만보니 객체를 생성하고 난 뒤 언제나 값을 대입하는 기능을 호출함
# 객체를 만들때, 값을 전달해도 되지 않을까. 객체가 생성될때 자동으로 호출되는 아주 특별한 함수가 있음
# 이 특별한 함수를 '생성자 함수'(constructor)라고 부름. 파이썬은 이 용도의 함수명을 미리 정해놓음. __init__()
# 이 생성자 함수의 파라미터에 값을 전달하여, 생성하면서 값 대입이 가능해짐

print('-'*30)
print()
# 새로운 클래스를 설계하여 생성자 함수에 값 전달하는 실습
# [이름, 나이, 주소] 정보를 묶어서 가질 수 있는 객체를 만들기 위한 클래스를 설계
class Member :
    def __init__(self, name, age, address):
        print('Member 클래스로 객체를 생성했습니다.')
        # [이름, 나이, 주소]를 저장하기 위한 멤버변수 선언. 멤버변수는 이 클래스의 소속임을 보여주기 위해 self 키워드필요
        # 파라미터로 전달받은 값들을 멤버변수에 대입
        self.name, self.age, self.address = name, age, address

    # 멤버 변수를 출력해주는 기능함수 정의
    def show(self) : # 파이썬 클래스 안에 함수는 무조건 첫번째 파라미터로 self를 등록해야함(멤버함수)
        print('이름:', self.name)
        print('나이:', self.age)
        print('주소:', self.address)
        print()

# 위 설계도 class로 [이름, 나이, 주소]를 한 번에 저장하는 객체를 생성
m1 = Member('sam', 20, 'seoul')
m2 = Member('robin',25,'incheon')
m3 = Member('hong',30,'paris')

m1.show()       
m2.show()
m3.show()


# m1.Member('sam', 20, 'seoul').show()

# 각 객체의 나이를 출력하고 싶으면
print('나이', m1.age)
print('나이', m2.age)
print('나이', m3.age)



member_list = [m1, m2, m3, Member('hong', 20, 'new york')]
for member in member_list :
    member.show()


print()
#--------------------------------------------------------

#[이름, 파이썬, 웹, AI] 성적데이터를 저장하기 편하도록 4개 데이터를 한번에 저장하는 객체를 설계하여 사용
class Score() :
    # 객체의 초기값을 설정하기 위한 생성자 함수 -- 객체 생성할때 전달되는 4개의 값으로 초기화
    def __init__(self, name, python, web, ai):
        self.name, self.python, self.web, self.ai = name, python, web, ai
    
    # 멤버변수의 값을 출력해주는 기능함수 설계하기
    def show(self) : # 멤버함수의 첫번째 파라미터에 언제나 self 등록
        print(self.name, self.python, self.web, self.ai)
        print()
    # 총점을 계산하여 리턴해주는 기능함수 설계 
    def get_total(self) :
        return self.python + self.ai + self.web  
        
# class는 아직 설계도면. 아직 객체가 되지 않았기 때문에 사용이 불가능
# class 설계대로 멤버(변수4개 함수1개)를 가지는 객체를 활용하여 사용
s1 = Score('sam', 80, 70, 50)
s1.show()

s2 = Score('robin', 70, 90, 10)
s2.show()


# 만약 학생별 성적의 총점을 저장하고 싶다면
# 직접 계산하기에는 학생이 많아서 번거로움
# Score 객체안에 총점을 계산하여 주는 기능함수가 있다면?

total1 = s1.get_total()
print('1번 학생의 점수 총점', total1)

total2 = s2.get_total()
print('2번 학생의 점수 총점', total2)

# module_a에 클래스를 설계하고 사용
# import module_a
# module_a.Score()

from module_a import Person
p1= Person('park', 20)
p1.display()

p2= Person('choi', 30)
p2.display()

# 객체 안에 변수와 함수가 같이 존재
# 객체 밖에도 변수와 함수를 같이 만들수 있음
# 그래서 용어를 분리했음
# 객체 밖에서 값을 저장하는 것을 변수, 기능코드가 있는 영역을 함수라고 함
# 객체 안에서 값을 저장하는 것을 '속성 property'(멤버변수), 기능코드가 있는 영역을 메소드(멤버함수)라고 함

a = 10 #변수
def aaa() : # 함수
    pass

p1.name



