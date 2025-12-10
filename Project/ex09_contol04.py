# 기타 제어문 break, continue : 반복문(while, for)을 제어하는 추가 제어문법

for n in range(1,11) :
    if n == 5:
        break
    print('n:', n)
print()
# 1에서 10까지 반복하는데, n이 5가되면 멈춰라


for n in range(1,11) :
    if n == 5:
        continue # 1에서 10까지 반복하는데, n이 5가되면 실행하지말고 6으로 넘어가
    print('n:', n)
print()

for n in range(1,11) :
    print('n:', n)
    if n == 5:
        continue
print()


# 무한 루프 = 반복을 하되, 특정 조건이 되면 반복 종료.
num = 0 
while True :
    print('공부해')
    num = num+1
    if(num == 100) :
        break
        print('그만해')

print('ㅁㅁㅁㅁ')


# 응용하면, 특정 입력값이 들어올대까지 입력을 계속 받아라
while True :
    word = input('>>')
    if word == "exit" :
        break

    print(word)

# while, for 중 어느것을 사용해서 반복 논리를 만들것인가
# 1. while  : 반복횟수가 명확하지 않을때, 특정 조건에 도달할때까지 반복할때 사용
# 2. for    : 몇번 반복할지 횟수 예측이