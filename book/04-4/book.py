temp = reversed([1,2,3,4,5,6])
for i in temp : 
    print("첫번째 반복문: {}".format(i))
for i in temp : 
    print("두번째 반복문: {}".format(i))
print()
numbers = [1,2,3,4,5,6]

for i in reversed(numbers) : 
    print("첫번째 반복문: {}".format(i))
print()
for i in reversed(numbers) : 
    print("두번째 반복문: {}".format(i))



#enumerat()
example_list=["요소A", "요소B", "요소C"]
i = 0
for item in example_list :
    print("{}번째 요소는 {}입니다.".format(i, item))
    i += 1
print()

example_list=["요소A", "요소B", "요소C"]
for i in range(len(example_list)) :
    print("{}번째 요소는 {}입니다.".format(i, example_list[i]))
    
print()

#join()

print("::".join(["1", "2", "3", "4", "5"]))