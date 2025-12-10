# for i, value in enumerate([1,2,3,4,5,6]) :
#     print("{}번째 요소는 {}입니다.".format(i,value))

# a, b = 97, 40
# divmod(a, b)
# x, y = divmod(a, b)
# print(x)
# print(y)

# # with 키워드
# # 파일을 엽니다.
# with open("basic.txt", "w") as file :
#     # 파일에 텍스트를 씁니다.
#     file.write("Hello Python Programming")


# 기본 자료형 복사
def primitive_change(b) :
    b = 20

a = 10

print(a)
primitive_change(a)
print(a)

# 객체 자료형 복사
def object_change(d) :
    d.append(4)

c = [1,2,3]

print(c)
object_change(c)
print(c)


def object_change2(f) :
    f = [4,5,6]

e = [1,2,3]

print(e)
object_change2(e)
print(e)