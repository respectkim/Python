#1.
# def sel_max () :
#     a = int(input("첫번째 정수 입력: "))
#     b = int(input("두번째 정수 입력: "))
#     c = int(input("세번째 정수 입력: "))
#     print('가장 큰수: ', max(a, b, c))

# # 여기까지만 했을 때는 출력이 없음
# sel_max() # sel_max 함수 호출
# print()

# def sel_min() :
#     num1 = int(input("첫번째 정수 입력: "))
#     num2 = int(input("두번째 정수 입력: "))
#     num3 = int(input("세번째 정수 입력: "))
#     print("가장 작은 수:", min(num1, num2, num3)) 

# sel_min()      
                   
# 반복문을 사용한다면
# def sel_min() :
#     output = []
#     for i in range(3) :
#         num = int(input("{}번째 정수 입력: ".format(i+1)))
#         output.append(num) # 리스트에 추가. 리스트에 추가할때는 = 등호를 사용하는 것이 아님.
#     print("가장 작은 수: ", min(output))

# sel_min()


#2. 
# Fah = 1.8*cel+32

# def cel_to_fah (cel) :
#     return 1.8*cel+32
# c = float(input("섭씨온도 입력 : "))
# print(cel_to_fah(c))


# def fah_to_cel (fah) :
#     return (fah - 32) /1.8
# f = float(input("화씨온도 입력 : "))
# print(fah_to_cel(f))


#3
def dan(a, b) :
    if min(a,b) == a :
        for i in range(a, b+1) :
            for j in range(1,10):
                print(f"{i} x {j} =", i*j)
            print()
    else: 
        for i in range(b, a+1) :
            for j in range(1,10) :
                print(f"{i} x {j} =", i*j)
            print()

dan(3,5)

dan(9,6)

#4.
def pivo(a=0,b=1,x=5) :
    suyeol = [a,b]
    for i in x:
        suyeol.append(i)