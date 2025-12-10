#피라미드 만들기
output = ""

for i in range(1,10) : # i는 1~9 세트가 있다
    for j in range(0, i) : 
        output = output + "*" # 그 중 j는 i번째 마다 '*'을 하나씩 부여받는다 
    output += "\n" # output은 줄을 바꾼다
print(output)


print()

output = ""

for i in range(1,10) : # i는 1~9 세트가 있다
    output += ("*" * i)  
    output += "\n" # output은 줄을 바꾼다
print(output)



# 출력 결과. 우측에 있는 것은 각 행의 출력문까지의 결과를 나타내기 위한 코드. 누적으로된 코드이기 때문에 그 위까지 출력됨 
# *             i=1, j=0, output='*\n'
# **            i=2, j=1, output='*\n**\n' 
# ***           
# ****
# *****
# ******
# *******
# ********
# *********

