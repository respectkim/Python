#2 
#딕셔너리의 리스트 선언

pets = [
    {"name" : "구름", "age" : 5},
    {"name" : "초코", "age": 3},
    {"name" : "아지", "age" : 1},
    {"name" : "호랑이", "age" : 1},
]
print(len(pets))
print()
print("# 우리 동네 애완 동물들")
for i in range(0,len(pets)) :
    print('{} {}살'.format(pets[i]["name"], pets[i]["age"]))


# 3. numbers 내부의 숫자가 몇 번 등장하는 출력하는 코드
# 숫자는 무작위로 입력해도 상관없음
numbers = [1,3,5,66,7,4,2,1,4,3,2,1,4,8,9,90,4,2,1,4,5335]

counter = {}

# counter[0] --> {number[0] : number[0].count(0)} 
# 출력 예제 : {1:3, 2:5, 3:6 ---} 등등


for number in numbers :
    if number not in counter :
        counter[number] = 1
    else: 
        counter[number] +=1
print(counter)
print()

#4 
# 딕셔너리를 선언합니다.
character = {
    "name" : "기사",
    "level" : 12,
    "items" : {
        "sword" : "불꽃의 검",
        "armor" : "풀플레이트"
    },
    "skill" : ['베기', '세게 베기', '아주 세게 베기']    
}

for key in character :
    print(key)



