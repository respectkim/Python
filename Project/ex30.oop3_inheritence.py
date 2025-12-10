# 상속 inheritence -- 이미 설계된 다른 클래스를 상속받아 거기에 새로운 멤버만 추가하는 문법

# 문법 학습 전, 대략 적인 상속의 필요성(개념)
# 게임개발 시 로봇 캐릭터 필요(이동기능, 공격기능)

class Robot :
    # 이동기능
    def move(self) :
        print('아장아장 걸어가요')
    # 공격기능
    def attack(self) :
        print('주먹발사!!!')

# Robot 객체 생성
r = Robot()
r.move()
r.attack()
print()

r2 = Robot()
r2.move()
r2.attack()
print()


# 캐릭터 종류 추가 [공중 유닛] 날아다니는 로봇
# FlyRobot 설계 [이동, 공격, 비행기능] (로봇 기능에 ++ 비행기능을 추가한 것)
# 원래 있던 Robot 클래스에 비행기능을 추가하면 모든 로봇에 비행기능이 추가됨
# 그렇다는 것은 다른 종류의 제품이라는 것이므로, 별도의 설계 도면이 필요함을 시사

class FlyRobot:
    # 이동 기능
    def move(self) :
        print('아장아장 걸어가요')
    # 공격기능
    def attack(self) :
        print('주먹발사!!!')
    # +비행 기능  
    def fly(self) :
        print('날아서 이동')

fr = FlyRobot()
fr.move()
fr.attack()
fr.fly()
print(  )

# 또 새로운 캐릭터 추가요청 (해상유닛). -- 수영하는 로봇 [Robot 기능 + 수영기능]
# 새로운 유닛 => 새로운 설계도(class)를 만들어야 함

class SwimmingRobot(Robot, FlyRobot): # Robot 클래스의 기능들을 굳이 직접 작성하지 않고 그대로 가져오기 (상속 - inheritence)
    # 그렇지만 위와같은 다중상속은 권장하지 않음
    # 이미 이동, 공격기능 보유한 상태 
    # 새로운 기능만 추가하면 됨
    def swimming(self) :
        print('음파-음파')
    def __init__(self):
        super().__init__()


sr = SwimmingRobot()
sr.move() # 만든 적이 없는 메소드, Robot클래스에 있던 메소드를 상속받아 내것인양 사용
sr.attack() # 상속 받은 메소드
sr.swimming() # 새로 추가한 메소드
sr.fly()
print()
print('-'*30)

# SwimmingRobot의 경우 Robot을 상속 받았으므로 기능구현을 직접 안해도, 편하게 물려받아 내것인양 사용 가능




# 상속(inheritence)의 문법
# First - Second

class First:
    # 생성자를 만들어서 멤버변수 a 만들기
    def __init__(self):
        self.a = 10
        print('First class 객체가 생성되었습니다')
    
    # 내 멤버 변수를 출력하는 기능 메소드
    def show(self):
        print('a:', self.a)
    

# Fist 클래스를 상속하는 Second 클래스 설계
class Second(First) :
    # 이미 First의 멤버들[a, show()] 를 보유한 상태
    
    # Second도 본인 멤버변수를 만들기 위해 초기화영역(생성자함수) 추가
    def __init__(self):
        super().__init__() # 명시적으로 상속해준 클래스의 생성자 함수를 해줘야만 함. must임. [super()이 상속해준 클래스 객체를 의미함]
        self.b = 20
        print('Second 객체를 생성했습니다.')
    
    #멤버값 출력 기능 [기존에 있는 show 기능이 마음에 들지 않아서 다시 만들때 override]
    def show(self) :
        # 상속해준 멤버 a의 출력은 그 클래스의 기능으로 출력하는 것을 권장
        super().show() # First의 show()가 발동됨
        print('b:', self.b)



# Second 객체 생성
s = Second() # 상속해준 First 객체도 같이 생성됨
# 상속해준 First의 멤버를 사용
print(s.a) # 상속 문법의 의미는 상속해준 First 객체의 멤버를 마치 내것인양 사용할 수 있도록 해주는 문법
print(s.b) # super부분이 주석되더라도 이건 가능. Second에서 새로만든 변수

# 멤버 값을 출력하는 기능 사용


# s.show() # 상속받은 멤버 출력 기능을 내 것인양 호출 [새로 추가된 Second의 b변수를 출력하지 않음]
# show() 기능을 오버라이드 하여, 개선된 기능을 사용
s.show() 

print('-'*36)
print()


# 상속과 오버라이드 메소드의 사용 마지막 연습 예제

# 예) 어떤 대학의 웹사이트의 회원 데이터 저장 [ 회원의 종류가 여러개일때 ]

# 회원별 취득해야하는 정보
# 일반회원 : 이름, 나이
# 학생 : 이름, 나이, 전공 
# 교수 : 이름, 나이, 연구과제
# 근장학생: 이름, 나이, 전공, 업무


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print('Person 객체를 생성했습니다.')

    def show(self) :
        print('이름 :', self.name)
        print('나이 :', self.age)


p = Person('sam', 20)
p.show()
print()


# 학생 회원 정보 저장을 위한 Student 클래스를 설계 및 생성[Person 클래스를 상속해서 + 전공만 추가]
class Student(Person) :
    def __init__(self, name, age, major):
        super().__init__(name, age)
        self.major = major
        print('Student 객체를 생성했습니다.')
    
    # 전공 정보도 출력하는 기능으로 show()를 개선
    def show(self):
        super().show() # 이름과 나이는 출력될것
        print('전공 :', self.major)

stu = Student('robin', 24, 'ai')
stu.show()

print()
stu1 = Student(input("이름:"), input('나이:'), input('전공:')) # 사용자가 입력해서 stu1를 사용
stu1.show() 


# 교수회원: [일반회원 + 교수]
class Professor(Person) :
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject
        print('Professor 객체를 생성했습니다.')
    
    # 전공 정보도 출력하는 기능으로 show()를 개선
    def show(self):
        super().show() # 이름과 나이는 출력될것
        print('연구과제 :', self.subject)

pro = Professor('park', 52, 'ai - analysis')
pro.show()



# 근장회원: [학생 + 근장 멤버]
class Albastudent(Student) :
    def __init__(self, name, age, major, task):
        super().__init__(name, age, major)
        self.task = task
        print('Albastudent의 객체가 생성됐습니다.')
    
    # 업무 정보도 출력하는 기능으로 show()를 개선
    def show(self):
        super().show() # 이름과 나이는 출력될것
        print('업무 :', self.task)

albastu = Albastudent('쫑', 25, '정치학', '리서치')
albastu.show()


# 만약 a라는 사람이 교수라면 교수에 대한 객체 사용

