# 숫자를 입력 받습니다.
raw_data = input('인치단위의 숫자를 입력해주세요.> ')


# 입력받은 데이터를 숫자 자료형으로 변경하고, cm 단위로 변경합니다.
inch = float(raw_data)
cm = inch * 2.54


# 출력합니다.
print(inch, "inch는 cm 단위로", cm, "cm입니다.")