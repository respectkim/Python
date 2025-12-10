def print_n_times(n, *values) :
    # n번 반복합니다.
    for i in range(n) :
        for value in values:
            print(value)
    # 단순 줄바꿈
        print()

# 함수를 호출합니다.
print_n_times(3, '안녕하세요.', '즐거운', '파이썬 프로그래밍')
    