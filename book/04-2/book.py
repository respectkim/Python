dictionary = {
    "name": "7D 건조 망고",
    "type": "당절임",
    "ingrediant": ["망고", "설탕", "메타중아황산나트륨", "치자황색소"],
    "origin" : "필리핀"
}

dictionary["price"] = 5000
print(dictionary)
# 출력: {'name': '7D 건조 망고', 'type': '당절임', 'ingrediant': ['망고', '설탕', '메타중아황산 나트륨', '치자황색소'], 'origin': '필리핀', 'price': 5000}
print()

dictionary["name"] = "8D 건조 파인애플"
print(dictionary)
# 출력: {'name': '8D 건조 파인애플', 'type': '당절임', 'ingrediant': ['망고', '설탕', '메타중아 황산나트륨', '치자황색소'], 'origin': '필리핀', 'price': 5000}
print()

del dictionary["ingrediant"]
print(dictionary) 
# 출력: {'name': '8D 건조 파인애플', 'type': '당절임', 'origin': '필리핀', 'price': 5000}  

#Key Error 예외

dictionary = {}
dictionary["key"]