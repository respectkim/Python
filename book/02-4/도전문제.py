# 구의 부피와 겉넓이
r = input("구의 반지름을 입력해주세요: ")
pi = 3.141592
print("= 구의 부피는 {}입니다.".format(4/3*pi*(int(r)**3)))
print(f"= 구의 부피는 {4*pi*int(r)**2}입니다.")

# 피타고라스의 정리
byun = input("밑변의 길이를 입력해주세요: ")
height = input("높이의 길이를 입력해주세요: ")
print(f"빗변의 길이는 {(float(byun)**2 + float(height)**2)**(1/2)}입니다.")