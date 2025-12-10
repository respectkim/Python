#2 
print(''' 빈칸을 채워 키와 값으로 이뤄진 각 리스트를 조합해 하나의 딕셔너리를 만들어보세요''')
# 숫자는 무작위로 입력해도 상관없습니다.
key_list = ['name', 'hp', 'mp', 'level']
value_list = ['기사', '200', '3', '5']
charactor = {}

for i in range(4) :
    charactor[key_list[i]] = value_list[i] 
    # charactor[key_list[0]] = value_list[0]
    # charactor[key_list[1]] = value_list[1]
    # charactor[key_list[2]] = value_list[2]
    # charactor[key_list[3]] = value_list[3]
    
print(charactor)


#3.
print('''1부터 숫자를 하나씩 증가시키면서 더하는 경우를 생각해봅시다. 몇을 더할 때 1000울 넘
는지 구해 보세요. 그리고 그때의 값도 출력해 보세요. 다음은 10000이 넘는 경우를 구한 예
입니다.''')

limit = 1000
i = 1
sum_value = 0
# sum은 파이썬 내부에서 사용하는 식별자이므로 sum_value라는 변수 이름을 사용합니다.

while i < 1000 :
    sum_value = sum_value + i
    i += 1
    if sum_value > 1000 :
        break
print(i)


print("{}를 더할 때 {}을 넘으며 그때의 값은 {}입니다.".format(i-1, limit, sum_value))

# 141을 더할때ㅔ 10000을 넘으며 그때의 값은 10011입니다.


#4
print('''1부터 1000까지의 숫자가 있다고 합시다. 이를 다음과 같이 계산한다고 했을 때, 최대가 되는
경우는 어떤 숫자를 곱했을 때인지를 찾아주세요''')
print('''어떤 수학적 문제를 프로그래밍으로 풀 때는 크게 두 가지 방법이 있습니다. 하나는 수학 상
식에 기초해서 푸는 것이고, 다른 하나는 공식은 모른다고 가정하고 반복문을 사용해서 원하
는 조건의 값을 찾는 것입니다.
이번 문제는 반복문을 사용하여 모든 경우를 찾는 방법으로 풀어보세요.''')

max_value = 0
a = 0
b = 0

for i in range(1, 100):
    j = 100 - i
    
    #최대값 구하기
    if i * j > (i+1) * (j-1) :
        max_value = i*j
        a, b = i, j
        break

print('최대가 되는 경우: {} * {} = {}'.format(a, b, max_value)) 
