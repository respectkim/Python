# 클래스 변수, 메소드 == 객체를 생성하지 않아도 사용이 가능한 멤버 [클래스명.멤버명]

# '신림고' 학생 명단 관리 서비스
# 학생마다 [이름, 학년]을 묶어서 저장하기 위해 그룹(class) 만들기
# 추가로 학생개체 안에 학교명 정보를 저장하고 싶음. 그런데 모두 같은 학교 학생들이면 굳이 학교명을 학생마다 변수로 가질 필요 없음
# Student 클래스로 만든 모든 객체들이 하나의 변수값을 공유하고 싶을때 [클래스 변수]를 만들어 사용할 수 있음
class Student:
    school_name = '신림고등학교' # 클래스 변수: 클래스에서만 사용하는 변수 - 클래스에 단 하나만 있는 변수
    def __init__(self, name, grade):
        self.name = name # 학생마다 다른 이름 - 객체마다 존재하는 변수
        self.grade = grade # 학생마다 다른 학년 - 객체마다 존재하는 변수
    
# 위 설계(멤버변수 2개)를 가진 객체 생성
stu1 = Student('sam', 1) # 이름, 학년정보 기재
stu2 = Student('robin', 2) # 이름, 학년정보 기재

print(stu1.name, stu1.grade, '-', Student.school_name)
print(stu2.name, stu2.grade, '-', stu2.school_name) # 객체명. 변수명으로 클래스변수를 사용하는 것은 권장하지 않음. 마치 객체마다 변수가 있는 것처럼 오해될 수 있음
print()
# 클래스 변수는 모든 객체들이 공유하여 사용이 가능하기에 마치 본인이 갖고 있는 변수인것 처럼 사용하는 것도 가능

# 객체명을 사용하면 안되는 이유
stu2.school_name = '종로 고등학교' # 객체명을 이용해서 클래스명 변경을 시도하는 것임 -- stu2 객체에 새로운 멤버변수를 추가한것
print(stu1.name, stu1.grade, '-', stu1.school_name) # 클래스 변수가 출력
print(stu2.name, stu2.grade, '-', stu2.school_name) # 새로운 멤버변수가 출력
print()


# 클래스변수를 제어하려면 클래스명[.]으로 접근
Student.school_name = '영생고등학교'
print(stu1.name, stu1.grade, '-', 'stuent 스쿨:', Student.school_name)
print(stu2.name, stu2.grade, '-', 'stu2 스쿨:', stu2.school_name)
print()


# 클래스 변수가 있다면 클래스 메소드도 있음
class Hello:
    # 일반 메소드
    def show(self) :
        print('this is show method')
    # 클래스메소드 - 클래스 메소드가 되려면 파이썬 인터프리터에게 '데코레이터 @'를 이용하여 클래스 메소드라고 명시해야함
    @classmethod 
    def output(self) :
        print('output!!!!!!')

# 일반 멤버함수(메소드) 객체를 생성하지 않으면 호출할 수 없음
# # Hello.show() #에러
# a = Hello()
# a.show()

# 객체를 생성하지 않아도 '클래스명[.]' 을 통해 메소드 호출이 가능
Hello.output() 

# 대표적인 사용모습. 현재시각

import datetime

now = datetime.datetime.now()
print(now)

