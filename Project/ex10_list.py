# 파이썬에서 대량의 데이터를 다루는 문법 존재. [list, tuple, dictionary, {set} ]

# 대량의 데이터를 다루는 별도의 문법이 등장한 이유

# 학생 3명의 성적데이터 저장

a = 70
b = 90
c = 60


#데이터를 출력하려면
print(a)
print(b)
print(c)

# 반복문으로 해결 안됨. 변수이름이 다르기 때문에
for n in range(3) :
    print(a) # ????? 이 결과는 a를 3번 출력하는 결과밖에 안됨

# 총합은 아래처럼 가야 할것.
total = a + b + c
# 그런데 데이터가 굉장히 많다면 이는 매우 불편함

# 이때 리스트 같은 대량의 데이터를 다루는 문법이 있다면
aaa = [70, 90, 60, 50]
print(aaa) # aaa 리스트 3개가 출력됨
print(aaa[0]) # aaa의 0번 인덱스 출력
print()
for e in aaa :
    print(e)
print()
print(e) # 위 for 문에서 마지막 단계가 50이 되었으므로 이 행의 값은 50으로 나타남

# 1. list[] - 요소의 값 변경 및 추가 / 삭제 가능
aaa = [10, 20, 30, 40, 50, 60, 77, 45] # 용어 : 인덱스, 요소
# 리스트를 저장한 변수를 출력하면 그 안에 있는 값들을 모두 보여줌
print(aaa)
# 자료형을 확인하기
print(type(aaa)) # -- list라는 자료형으로 출력됨

# 요소값을 개별 사용하는 것 - 인덱스의 번호를 사용
print(aaa[0])
print(aaa[1])
print(aaa[2])
print(aaa[3])
print(aaa[4])
print(aaa[5])
print(aaa[6])
print(aaa[7])
# print(aaa[8]) # 번호에서 벗어난건 에러로 나타남
print()
for i in range(3) : 
    print(aaa[i])
print()


print(aaa[0:3] + aaa[4:7])
print()

# 요소의 개수가 많으면 인덱스번호를 직접 쓰기 번거로움. 반복문으로 인덱스번호를 자동으로 증가되도록
for n in range(4) :
    print(aaa[n])
print()

for n in range(5, -2, -1) :
    print(aaa[n])
print()

# for 문의 대량의 데이터에서 요소를 반복적으로 뽑아오는 것임. 인덱스를 뽑지 말고, 그냥 aaa 리스트의 요소를 뽑으면
for e in aaa :
     print(e)
print()

# 만약 역순 출력을 하고 싶다면
for n in range(3, -1, -1) :
    print(aaa[n])

# 역순의 다른 방법
for n in range(4) : # 0~3
    print(aaa[3-n]) # 3, 2, 1, 0
print()

# 1~3번 방의 요소만 출력 [범위 출력]
for n in range(1,4):
    print(aaa[n])
print()

# 모든 요소값에 1을 더한 값을 출력하세요.
for e in aaa :
    print(e+1)
print()

# 모든 요소값을 더한 총합계산 가능
total = 0
for e in aaa :
    total = total+e
    #print('현재 횟수: ',  )
    print('현재 입력값: ', e)
    print('현재 토탈값: ', total)
    print()

print(total)

# 리스트 요소 중 가장 큰 값 출력

# ----------------------------------------
print('-'*30)
m = aaa[0]
if m < aaa[1] :
    m = aaa[1]
if m < aaa[2] :
    m = aaa[2]
print(m)

# ----------------------------------------
print('-'*30)
m = aaa[0]
for n in range(1, 4) :
    if m < aaa[n] : m= aaa[n]
print(m)

# ----------------------------------------
print('-'*30)
max(aaa) # max 함수를 사용하면 가장 큰 값을 구할 수 있음


print()



# 요소값 변경 -- 인덱스 번호 사용

aaa[0] = 100
print(aaa)

# 새로운 요소 추가 - append(), insert()
# aaa[4] = 50 --> 단순 삽입은 에러
aaa.append(50) # 50이라는 값을 리스트의 '마지막'에 추가
print(aaa)

aaa.insert(1,600)
print(aaa)

aaa.insert(aaa[2],600)
print(aaa)

aaa.insert(aaa[0],600)
print(aaa)

# 요소 삭제 - remove(), del 연산자, clear()
aaa.remove(100) # 100이라는 값을 지닌 요소를 제거
print(aaa)
#-----------
del aaa[2] #aaa[2] 요소를 제거
print(aaa)

aaa.clear() # 모두 삭제, 요소가 없는 리스트로 변경
print(aaa)

# 요소 개수를 알려주는 파이썬의 내장함수 len()
print("요소개수",  len(aaa) )

# 요소들의 자료형이 달라도 상관없음.
aaa = [10, 3.14, False, 'sam']
print(aaa)

# 반복문으로 접근가능
for e in aaa :
    print(e)
print()

# 리스트가 가진 여러 유용한 기능함수
#1) 요소의 순서를 뒤집기
aaa.reverse() # 원본 리스트가 변경됨.
print(aaa)

#2) 요소의 정렬
aaa = [4, 4, 15, 6, 7, 82, 33, 10]
aaa.sort()
print(aaa)

# aaa = 4, 4, 15, 6, 7, 82, 33, 10
# print(aaa)

# 3)요소 중 특정 값의 인덱스 번호(위치) 얻어오기
idx = aaa.index(15) # 15 가있는 위치번호
print(idx)

#4) 특정 값이 리스트 안에 있는지 여부. in 연산자
print(7 in aaa) # T
print(70 in aaa) # F
print(5 not in aaa) # T

#5) 특정값이 리스트 안에 몇 개인지
print( aaa.count(4), "개" ) 

#6) 특정값을 꺼내오기 --- 원본에서 없어지는 것임
n = aaa[2] # 이건 사용하는 것
print(n)
print(aaa)

n = aaa.pop(2) # 이게 꺼내오는 것임
print(n)
print(aaa) #원본에서 pop(2)에 해당하는 값이 사라져있음

#7) 다른 리스트를 한 번에 추가하기 [리스트의 확장]
aaa = [10, 20, 30]
bbb = [4, 5, 6]

aaa.extend(bbb)
print(aaa)

# .extend 기능 잘 안씀. 왜냐면 +연산을 하면 확장하는 것이 발동함
ccc = [700, 800, 900]
print(aaa+ccc)

#-----------------------------------------
# 2차원 리스트 -- 리스트의 요소가 또 다른 리스트
aaa= [[10,20,30], ['aa','bb','cc'], [3.14, 12.2, 300, 500]]
print(aaa)

print(aaa[0])
print(aaa[0][0])

print(aaa[1][0])

# len()기능은 리스트의 요소개수를 알려줌
print(len(aaa)) # 3개 -- 큰 덩어리 요소의 개수
print(len(aaa[0])) # 3개
print(len(aaa[1])) # 3개
print(len(aaa[2])) # 4개 -- 각 덩어리의 요소 개수

# 각 요소 값을 접근해서 사용
print(aaa[0][0], end='\t')
print(aaa[0][1], end='\t')
print(aaa[0][2], end='\t')
print()

print(aaa[1][0], end='\t')
print(aaa[1][1], end='\t')
print(aaa[1][2], end='\t')
print()


print(aaa[2][0], end='\t')
print(aaa[2][1], end='\t')
print(aaa[2][2], end='\t')
print(aaa[2][3], end='\t')
print()

# 반복문으로 위 작업을 처리
a = len(aaa[0])
for n in range(a) : # n에 [0,1,2]가 입력됨
    print(aaa[0][n], end='\t') # print(aaa[0][0])   print(aaa[0][1])    print(aaa[0][2])
print()


a = len(aaa[1])
for n in range(a) :
    print(aaa[1][n], end='\t')
print()

a = len(aaa[2])
for n in range(a) :
    print(aaa[2][n], end='\t')
print()
print()


#

for k in range(len(aaa)) :
    a = len(aaa[k])
    for n in range(a) :
        print(aaa[k][n], end='\t')
    print()
print()


for row in aaa :
    for col in row :
        print(col, end='\t')
    print()
print()

print("aaaaas")

# =--=-=-=-------------------
print()

# 리스트를 사용하여 여러 데이터를 다루는 예제
# 예제 1. 학생 성적의 총합과 평균을 계산
score_list = [80, 75, 64, 92, 96]

total = 0
for score in score_list :
    total += score
print('총점: ', total)
print('평균: ', total/len(score_list))
print()
# 예제 2. 일주일의 온도 중 가장 더운 날의 온도, 요일은? (데이터가 저장되있는 순서는 [월, 화, 수, 목, 금, 토, 일])
week_temp = [15, 15, 8, 16, 9, 7, 6]
highest = week_temp[0]
for temp in week_temp:
    if highest < temp : highest = temp
print('최고온도: ',highest)
idx = week_temp.index(highest)
print(idx)

if idx == 0 :
    print("월요일")
elif idx == 1 :
    print("화요일")
elif idx == 2 :
    print("수요일")
elif idx == 3 :
    print("목요일")
elif idx == 4 :
    print("금요일")
elif idx == 5 :
    print("토요일")
elif idx == 6 :
    print("일요일")

#-----------------------
week_list= ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
print(week_list[idx])
