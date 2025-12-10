#1
print('김종경')
print('김 종 경')
print('김  종  경')
print()

#2
print("김종경\n김 종 경\n김  종  경")
print()

#3
print("제 이름은", "김종경", "입니다.")
print("제 나이는", 32, "살이고요.")
print("제가 사는 곳은", "seoul", "입니다.")
print()

#4
print("제 이름은 {} 입니다".format("김종경"))
print("제 나이는 {} 살이고요".format(32))
print("제가 사는 곳은 {} 입니다".format("seoul"))
print()
print(f"제 이름은 {"김종경"} 입니다")
print(f"제 나이는 {32} 살이고요")
print(f"제가 사는 곳은 {"seoul"} 입니다")
print()

#5
print(4, "+", 5, "=", 4+5)
print(7, "*", 9, "=", 7*9)
print()

#6
print(5, "*", 1, "=", 5*1)
print(5, "*", 2, "=", 5*2)
print(5, "*", 3, "=", 5*3)
print(5, "*", 4, "=", 5*4)
print(5, "*", 5, "=", 5*5)
print(5, "*", 6, "=", 5*6)
print(5, "*", 7, "=", 5*7)
print(5, "*", 8, "=", 5*8)
print(5, "*", 9, "=", 5*9)
print()

#7
print("{} * {} = {}".format(5,1,5*2))
print("{} * {} = {}".format(5,2,5*2))
print("{} * {} = {}".format(5,3,5*3))
print("{} * {} = {}".format(5,4,5*4))
print("{} * {} = {}".format(5,5,5*5))
print("{} * {} = {}".format(5,6,5*6))
print("{} * {} = {}".format(5,7,5*7))
print("{} * {} = {}".format(5,8,5*8))
print("{} * {} = {}".format(5,9,5*9))
print()

#8
print("   *   ")
print("  ***  ")
print(" ***** ")
print("*******")
print()

#9
print("-"*35)
print("번호", "\t", "이름", "\t", "나이", "\t", "전공", "\t", "주소")
print("-"*35)
print("1", "\t", "sam", "\t", 20, "\t", "web", "\t", "seoul")
print("2", "\t", "robin", "\t", 25, "\t", "ai", "\t", "busan")
print("3", "\t", "park", "\t", 30, "\t", "data", "\t", "incheon")
print()

#10
print('''파이썬은
웹 애플리케이션, 데이터 과학, 인공지능 등
다양한 분야에 사용되는 배우기 쉽고 효율적인
프로그래밍 언어입니다.''')

# 변수 필요성 소개
# 예를 들어, 3단 구구단을 출력하는 프로그램을 만드는 것을 요청 받은 경우.

x = 6
print(x, "x", 1, "=", x*1)
print(x, "x", 2, "=", x*2)
print(x, "x", 3, "=", x*3)
print(x, "x", 4, "=", x*4)
print(x, "x", 5, "=", x*5)
print(x, "x", 6, "=", x*6)
print(x, "x", 7, "=", x*7)
print(x, "x", 8, "=", x*8)
print(x, "x", 9, "=", x*9)

# 위 처럼 값을 특정한 문자에 대입해놓고 사용하면 그 문자를 변수라고 부름
# 단, 이는 문자열 데이터와는 다름. 문자열은 표시할때 따옴표가 있어야함