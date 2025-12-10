# 파이썬의 표준(내장) 함수 중 활용이 많은 15개 소개
# 1. print() - 데이터를 화면에 출력
# 2. input() - 키보드로부터 문자열로 데이터를 입력
# 3. type() - 데이터 또는 변수의 타입을 리턴

# 4. len() - 문자열, 리스트 등의 길이를 알려주는 함수
message = 'Hello Python'
print(len(message))

aaa = [10, 20, 30]
print(len(aaa))

aaa.append(40)
print(len(aaa))

# 5. sum() : 반복가능한 데이터(리스트, 튜플, 딕셔너리)의 모든 요소 합을 리턴
total = sum(aaa)
print(total)

#6. min(), max(): 최소값, 최대값 리턴
bbb = [39,20,-81,-137,-66]
print(max(bbb))
print(min(bbb))

#7. abs() : 절댓값 함수
num = 100
print(abs(num))

bbb = [39,20,-81,-137,-66]
acac = map(lambda x : abs(x), bbb)

print(sum(acac))


#8. range() : 지정된 범위의 숫자 시퀀스를 만들어줌.
aa = range(5) # 0~4
print(aa) # range(0,5)
for n in aa :
    print(n)

#9. list() : 다른 형태의 iterable(반복할 수 있는) 객체들을 모두 list 타입으로 변환
aa =[]
bb=list()
print(bb)
cc = list('hello')
print(cc)

dd = list((10, 20, 30))
print(dd)

cc = list({'name' : 'sam', 'age' : 20})
print(cc) # key 값들 만으로 리스트 생성

#집합
dd = list({10, 20, 30, 20}) #set타입, (중복 저장이 안됨)
print(dd)

print(range(5))
print(list(range(5)))
aa = [n for n in range(5)]
print(aa)

#[별외] 문자열의 연산자 +, * --> 리스트도 있음
ee = [10,20,30] + [4,5,6]
print(ee)

ee = [10]*5 # 요소값 10을 5개 더 만듦
print(ee)

ee = [100, 200, 300] * 4
print(ee)

ee = [1]*20 + [0]*7
print(ee)
print(len(ee))

#10. map() : 반복 가능한 객체 각 요소에 특정 함수를 적용한 결과 리스트 리턴
aaa = [10, 20, 30]
print(aaa)
bbb = map(lambda n:n*2, aaa)
print(list(bbb))
print(bbb)

#11. filter() : 반복 가능한 객체 각 요소에 특정 함수의 조건값이 True인 결과 요소만 뽑아서 리스트를 리턴
aaa = [10,50,70,60,85,65]
bbb = filter(lambda n : n>=60, aaa)
print(bbb)
print(list(bbb))

#12. sorted() : 반복 가능한 객체의 정렬된 새로운 리스트를 반환
aaa = [40, 5, 20, 30, 47, 166, 22211]
bbb = sorted(aaa)
print(bbb)

ccc = sorted(aaa, reverse=True)
print(ccc)


#13. enumerate() : 순서가 있는 자료형(리스트, 튜플)에 인덱스 값을 포함하는 (index,valur)튜플로 리턴해주는 기능
aaa = ['sam','robin','hong']
for v in aaa :
    print(v)
print()

print(list(enumerate(aaa)))

for t in enumerate(aaa) :
    print(t[0], t[1]) #(index, value)

for idx, value in enumerate(aaa) :
    print(idx, value)

#14. zip()  여러개의 리스트의 요소들을 병렬로 묶어서 튜플의 반복자를 만들어냄
name_list = ['sam', 'robin', 'hong', 'park']
age_list = [20, 23, 28, 15]

people = zip(name_list, age_list)
print(list(people))

# 튜플 데이터를 딕셔너리 데이터로 교환 가능
people = zip(name_list, age_list)
vvv = dict(people)
print(vvv)

#15. any(): 요소 중 하나라도 조건에 맞으면 True, all()
limit = 3
ccc = [1,3,4,5,6]
# 요소들 중 하나라도 limit 보다 작은 값이 있는가?[소요시간이 기준시간보다 짧게 걸린 데이터가 있는가]
print(any( n < limit for n in ccc))

# all: 모든 요소가 조건에 맞아야 True
print(all( n < limit for n in ccc))

# 16. 형변환 연산자들. int(), float(), string(), bool(), list(), tuple(), dict(), set()

# --------------------------------

# [ 별 외 ] 기초 타입의 변수와 참조 타입의 변수의 차이. 그리고 조심할 점

# 파이썬의 타입 2종류
#1) 기초 타입: int, float, str, bool                                            [데이터를 저장하는 변수]
#2) 참조 타입: list, tuple, dict, set, object 등 기초 타입 제외한 나머지 모두       [객체의 주소를 저장하는 변수]


# 기초 타입 상황
a = 10
b=a
print('a:', a)
print('b:', b)
print()

b = 50
print('a:', a)
print('b:', b)
print()



# 참조 타입 상황

aaa = [100, 200, 300]

bbb = aaa

print(aaa)
print(bbb)

bbb[1] = 5000
print(aaa)


