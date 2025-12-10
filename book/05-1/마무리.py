#1-1
def f(x) :
    return 2*x+1 # 리턴 뒤에 연산식이 붙을 수 있음
print(f(10))

#1-2
def f(x) :
    return x**2 + 2*x + 1
print(f(10))


#2
def mul(*values) :
    output = 1
    for v in values :
        output *= v
    return output
print(mul(5,7,9,10))

#3
# def funtion (*value, valueA, valueB) : 에러
#     pass
# funtion(1,2,3,4,5)

def funtion (*value, valueA=10, valueB=20) :
    pass
funtion(1,2,3,4,5)

def funtion (valueA, valueB, *value) :
    pass
funtion(1,2,3,4,5)

def funtion (valueA=10, valueB=20, *value) :
    pass
funtion(1,2,3,4,5)