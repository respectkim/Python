# 리스트를 다루는 특별한 문법과 파이썬에 내장된 기능함수들

# 리스트를 생성하는 특별한 문법 존재 (리스트를 내포했다) (list comprehension)
# 반복문으로 리스트의 요소를 만들때 한줄로 간결하게 만들수 있는 문법

#1] 기존 방식대로 반복문으로 리스트를 생성.
aaa = [] # 빈 배열
for n in range(1,10) :
    aaa.append(n) # 뒤에 순차적으로 붙여넣기
print(aaa)   

bbb = [ n for n in range(1,10)] # bbb= [1,2,3,4,5,6,7,8,9]
print(bbb)


ccc = [10*n for n in range(1,10)] # ccc= [10,20,30,40,50,60,70,80,90]
print(ccc)

ddd = [n**2 for n in range(1,10)] # ddd= [ ]
print(ddd)

# 추가문법. 기존 리스트의 값중 특정 조건을 통과한 값만으로 새로운 리스트를 만들 수 있음
scores = [70,42,87,8,59,66,77,95] 
# 여기서 60점 미만을 걸러내서 새로운 리스트를 생성하고 싶다면

# 첫번째 방법:
eee = []
for score in scores :
    if score >= 60 :
        eee.append(score)
print(eee)

# 두번째 방법:
eee = [score for score in scores if score >= 60] # 실제 데이터분석 및 ml작업할때 필터링을 위해 자주 사용되는 문법
print(eee)


# 사용자의 입력된 숫자만큼 리스트의 요소를 만들기. 단, 리스트의 초기값은 0으로.
# num = int(input('개수: '))
# ggg = [0 for n in range(num)]
# print(ggg)

# 가장 쉽게 순차적인 값을 가지는 리스트 생성하는 방법 - 리스트를 만들어주는 함수. list()

for v in [1,2,3,4,5] :
    print(v)

for v in range(1,6) :
    print(v)
#--------------------------------------
hhh = [n for n in range(1,6)]
print(hhh)

ggg = range(1,6)
print(ggg)

# 위 두 출력값은 다름
#--------------------------------------
# 아래는 리스트함수를 활용해서 만드는 리스트값.
kkk = list(range(1,6)) # range가 만든 것을 리스트화해줘.
print(kkk)


print()
#----------------------------------------



#1] 리스트나, 튜플의 요소 중 최소값, 최대값, 합계를 구해주는 함수  
score_list = [48, 92, 74, 23, 5, 1, 8, 18]
print('최소값 : ', min(score_list))
print('최대값 : ', max(score_list))
print('합계 : ', sum(score_list))
print('평균 : ', sum(score_list)/len(score_list))

print(min(55,44,35,27,18)) # 18
print(max(55,44,35,27,18)) # 55
# print(sum(55,44,35,27,18)) # 안됨

# 딕셔너리는 key 값을 계산함. 즉, 원하는 값을 계산하지 않으므로 사용하지 않음
aaa = {'a': 10, 'b': 20, 'c': 30}
print(min(aaa)) # 
print(max(aaa))
print()


#2] 리스트나 튜플의 for 반복할때 인덱스 번호와 값을 동시에 주는 함수 (아이템스)
aaa = ['sam', 'robin', 'hong', 'park']
for value in aaa :
    print(value)
print()

for idx, value in enumerate(aaa) : # enumerate(aaa) --> aaa의 인덱스와 밸류값을 출력
    print(idx, ":", value)
print()

#3] 요소의 순서를 뒤바꾸는 함수 ==> reversed() -- 원본리스트는 변경되지 않고 뒤바뀐 새로운 배열 리턴해줌
aaa = [10, 20,30,40,50]
bbb = reversed(aaa) # aaa 리스트 요소 위치를 바꾸어 새로운 리스트를 만들어내는 녀석(객체)을 줌. range와 같은 함수
print(aaa)
print(bbb) # 출력되지 않음. 

#range처럼 반복문을 사용하면, 뒤바뀐 요소를 줌
for v in bbb :
    print(v)
#for문이 싫으면 리스트로 만들기
ccc = list(reversed(aaa))
print(ccc)

#혼동하기 쉬운 리스트의 기능함수
aaa.reverse() # 리스트의 기능임. 이것은 원본리스트의 순서가 바뀜
print(aaa)
print()
# 새로 생긴 문법
# 파이썬 3.0 버전에서 부터 완전 도입된, {Set:집합} 자료형
aaa = {50, 10, 20, 30, 40, 50, 20, 10, 40} # 중복된 값을 저장하지 않음. 순서대로 저장하지 않음. 
print(aaa)

for v in aaa :
    print(v)

bbb = [10, 203, 50,50]
ccc = set(bbb)
print(ccc)