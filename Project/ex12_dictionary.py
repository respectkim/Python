# 3. Dictionary{} - 리스트처럼 요소의 추가/삭제/변경 모두 가능 [단, 인덱스번호 대신에 원하는 '식별자'로 요소를 구별함]

# {'key' : 'value', key:value, key:value}. key 값은 숫자, 문자 상관없지만 숫자는 굳이? 그러므로 대부분 문자로 씀

ccc = {'name' : 'sam', 'age' : 20, 'address':'seoul'}  # 콤마를 기준으로 요소가 나뉨. 그러므로 이건 3개의 요소를 지닌 변수
print(ccc)
print(type(ccc))

# 요소 개별 값을 사용 == '식별자' key를 사용
print(ccc['name'])
print(ccc['age'])
print(ccc['address'])

# 요소값 변경
ccc['age'] = 25
print(ccc)

#요소 추가는 조금 다름
ccc['email'] = 'aaa@aaa.com'
print(ccc)


# 요소 제거
del(ccc['email'])
print(ccc)

# 요소 모두 삭제
ccc.clear()
print(ccc)

# in 연산자를 활용해서 값을 찾는게 아니라, 식별자를 찾아서 그 안의 값을 불러와야 함
ccc = {'name' : 'robin', 'age' : 60, 'address':'busan'} 
if 'name' in ccc : # 'name'이라는 식별자가 존재하는가?
    print('name: ', ccc['name'])

# 만약 존재하지 않는 식별자를 사용하면 에러
# print(ccc['tel']) #error

# 에러가 걱정이라면 in 연산자로 검사해야 하지만 이도 번거롭다면.
# 그래서 특정식별자의 값을 []로 접근하지 말고 값을 얻어주는 기능함수 get()를 활용할 것
value=ccc.get('address')
print(value)

value=ccc.get('tel')
print(value)
print()

#반복문으로 딕셔너리에 요소값들을 접근하기
#range는 불가능
for a in ccc : # 요소값이 아니라 식별자 key가 뽑아짐
    print(a)
print()

# 딕셔너리는 다른 리스트, 튜플과 다르게 요소값이 for로 뽑아지지 않고 key가 뽑아짐
# 요소값을 사용하고 싶다면 뽑아진 키를 이용하여 값을 취득해야함

for key in ccc : # 요소값이 아니라 식별자 key가 뽑아짐
    print(key)
    print(key, ccc[key]) # key는 ccc['name'], ccc['age'], ccc['address']

#print(ccc['name'])

# dictionary에 (key, value) 튜플쌍을 갖고 있는 item이라는 녀석으로 for 사용가능
items = ccc.items()
print(items)
print()

for item in ccc.items() :
    print(item)
    key, value = item
    print(key, value)
print()

for key, value in ccc.items() :
    print(key, value)
print()