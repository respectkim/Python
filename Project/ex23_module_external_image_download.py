# 네트워크 상의 이미지파일을 다운로드 하는 프로그램

# requests [외부모듈 - 별도 설치 필요(터미널 > pip install requests)] 

import requests
address = 'https://cdn.pixabay.com/photo/2021/02/12/12/19/starbucks-6008411_1280.jpg' #이미지 파일의 경로(url)
address = 'https://cdn.pixabay.com/photo/2023/12/07/06/56/women-8434932_1280.jpg' 
address = input('다운로드 원하는 이미지의 url을 입력 :')
response = requests.get(address)
print('응답코드:', response.status_code)
#print(response.text) # 이미지는 글씨가 아님. 당연히 깨져보임. 알수없는 글자가 표시됨
# > 이미지는 2진수의 픽셀정보를 소유하고 있음
# response 응답객체는 본인이 읽어온 바이너리데이터를 16진수로 보여주는 기능을 갖고 있음
print(response.content)
print()

# 읽어온 이미지 파일 데이터 덩어리를 내 컴퓨터에 파일로 저장하기(파일 처리 표준함수 open())
# file = open('download/aaa.jpg', 'wb') # wb: write binary

# 파일명이 같으면 기존 파일이 덮어쓰기 되기에 중복되지 않은 이름으로 파일명을 만들어야함
# 가장 많이 활용되는 방법은 날짜와 시간 정보를 이용하여 파일명을 생성
import datetime

now = datetime.datetime.now()


# file_name = 'IMG_'+ str(now)
# file_name = file_name.replace(' ', '')
# file_name = file_name.replace('-', '')
# file_name = file_name.replace(':', '').replace('.','') # 이렇게 주르륵 붙일 수 있음. 메소드체인 기법이라고 함
# file_name = file_name + '.png'

# 날짜를 이용한 특정 서식 모양(포맷)으로 만들어주는 기능이 now 시간 객체에 이미 존재함
file_name = 'IMG_' + now.strftime('%Y%m%d%H%M%S') + ".png" # strftime: 스트링으로 포맷 해줘 - 타임을



print(file_name)
file = open('download/'+file_name, "wb")
file.write(response.content) # 바이너리 코드를 파일에 쓰기(저장)
file.close()

