# 딕셔너리 선언'
dictionary = {
    "name": "7D 건조 망고",
    "type": "당절임",
    "ingrediant": ["망고", "설탕", "메타중아황산나트륨", "치자황색소"],
    "origin" : "필리핀"
}

# 존재하지 않는 키에 접근
value = dictionary.get("존재하지 않는 키")
print("값:", value)

# None 확인 방법
if value == None :
    print('존재하지 않는 키에 접근했었습니다.')

print()

# 별도
value = dictionary.get("name")
print("name:", value)
print()

# None 확인 방법
if value == None :
    print('존재하지 않는 키에 접근했었습니다.')

