#1 
numbers = [1,2,3,4,5,6]
print('::'.join(map(lambda a : str(a), numbers)))

#2
numbers = list(range(1, 10 + 1))

print('홀수만 출력하기')
print(list(filter(lambda x : x%2 == 1, numbers)))

print('3 이상 7 미만 출력')
print(list(filter(lambda x : 3 <= x < 7, numbers)))

print("제곱해서 50미만 출력")
print(list(filter(lambda x : x**2 < 50, numbers)))
