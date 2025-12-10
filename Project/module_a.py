title = 'Hello python module'

def show() :
    print('show module a')


class Person() :
    # 객체가 생성될때 자동으로 호출되는 아주 특별한 이름의 함수... 생성자 함수
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    # 멤버변수의 값을 출력해주는 기능함수 설계하기
    def display(self) :
        print('이름: ', self.name)
        print('나이: ', self.age)
        print()

    #생성자 함수와 반대로 메모리에서 이 객체가 더이상 피요 없을때 자동으로 실행되는 특별한 함수 -- 소멸자 함수
    def __del__(self):
        print('객체가 소멸되었되었습니다. : ', self.name)


