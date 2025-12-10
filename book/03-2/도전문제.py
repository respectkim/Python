#1
dialogue = input('입력: ')



# 날짜/시간과 관련된 기능을 가져옵니다.
import datetime

# 현재 날짜/시간을 구하고
# 쉽게 사용할 수 있게 월을 변수에 저장합니다.
now = datetime.datetime.now()
hour = now.hour

if '안녕' in dialogue :
    print("안녕하세요.")
elif '몇 시' in dialogue :
    print(f"지금은 {hour}시입니다.")
else :
    print(dialogue)
#---------------------------------------

# if dialogue == '안녕' \
#    or dialogue == '안녕하세요' :
#     print("안녕하세요.")
# elif dialogue == '지금 몇 시야?' \
#    or dialogue == '지금 몇 시에요?':
#     print(f"지금은 {hour}시입니다.")
# else :
#     print(dialogue)

