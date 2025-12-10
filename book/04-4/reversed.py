#리스트를 선언하고 뒤집습니다.
list_a = [1,2,3,4,5]
list_reversed = reversed(list_a)

# 출력합니다.
print("# reversed() 함수")
print("revered([1,2,3,4,5]): ", list_reversed) # 변수를 단순 리버스드 시킨 변수는 출력되지 않음
print("list(revered([1,2,3,4,5])): ", list(list_reversed)) # 변수를 리버스드 시킨 것을 리스트로 만들어야 출력됨
print()

# 반복문을 적용해봅니다.'
print("# reversed() 함수와 반복문")
print("for i in reverd([1,2,3,4,5]):")
for i in reversed(list_a) :
    print("-",i)