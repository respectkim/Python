#2
numbers = [273, 103, 5, 32, 65, 9, 72, 800, 99]
for number in numbers :
    if number >= 100 :
        print("- 100 이상의 수", number)

#3-1
numbers = [273, 103, 5, 32, 65, 9, 72, 800, 99]
for number in numbers :
    if number % 2 == 1 :
        print("{} 는 홀수입니다.".format(number) )
    else:
        print("{} 는 짝수입니다.".format(number) )

print()

#lenth = str(number)
lenth = str(number)

for number in numbers :
    if len(lenth) == 3 :
        print('{} 는 3자릿수입니다.'.format(number))
    elif len(lenth) == 2 :
        print('{} 는 2자릿수입니다.'.format(number))
    elif len(lenth) == 1 :
        print('{} 는 1자릿수입니다.'.format(number))
