# 데이터 분석을 통한 서비스를 개발하려면 데이터 수집이 필요
# 1. 회사, 개인이 가진 매출데이터, 설문데이터, 회원데이터 등 엑셀파일 같은 형태의 데이터. [파일 입출력(표준함수 open)]
# 2. 날씨정보, 채용정보, 행사정보 등은 웹을 통해 서비스되는 데이터 [urllib request 모듈, 외부모듈(requests, BeutifulSoup)]

# 파이썬에서 웹 데이터를 불러서 분석하는 맛보기 수업

# 1) 네트워크 작업을 위한 모듈 추가
import urllib

# urllib.request.open
# 이렇게 사용해야 하지만 이렇게 하면 여러 줄을 써야 하는 귀찮음

from urllib import request # 이렇게 한 줄로 표현
# from urllib import * # 이렇게 하면 하위 모듈은 읽어오지 못함.(urllib에 있는 request, response는 읽지못함)
# request라는 하위모듈이 가진 네트워크 상의 파일을 열어주는 기능함수 호출
address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.txt'
url = request.urlopen(address)
data = url.read()
print(data)
print()

# 한글이 깨진다면 utf-8로 디코딩(해독) 해야함

print(data.decode('utf-8'))
print('-'*30)
print()


#2) 엑셀파일 같은 표형태의 대량의 값을 가진 데이터를 간단한 텍스트만 제공할때 어떤 문제가 있는지 확인
address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/bbb.txt'
url = request.urlopen(address)
data = url.read()
print(data.decode('utf-8'))
print('-'*30)
print()
# 데이터 구별 불가 ==> 분석이 안됨

#3) 데이터 구별을 위해 셀별로 띄어쓰기 도입. 1차 시도(한 줄 단위로 엑셀 행 처리, 띄어쓰기로 칸 처리)
address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ccc.txt'
url = request.urlopen(address)
data = url.read()
print(data.decode('utf-8'))
print('-'*30)
print()

# 띄어쓰기 방식의 문제점 확인 ... 값별로 분리해내기 . 왜? 분석하려면 분리해야 하니까
str_data = data.decode('utf-8')

# 한 행 (줄row) 별로 문자열을 분리. [줄바꿈 문자 \n을 기준으로 문자열 분리]
lines = str_data.split('\n')
print(lines)

# 한 줄 안에서 칸별로 분리 [줄별로 띄어쓰기[' ']를 기준으로 문자열 분리]
values = lines[0].split(' ')
print(values)
print('나이 :', values[1])
print('전공: ', values[2])
print()

values = lines[1].split(' ')
print('나이 :', values[1])
print('전공 :', values[2])
print()

# 그래서 등장한 칸별로 데이터 구분을 확실히 하기위해 ,(콤마)를 구분자로 하는 표기형식(파일형식)이 도입됨[csv] - 초기 웹 오픈api 표준안
address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ddd.csv'
url = request.urlopen(address)
data = url.read()
print(data.decode('utf-8'))

# 분석
lines = data.decode('utf-8').split('\n') # 줄 단위로 리스트 형태로 분리
print(lines)
print()

# 제목 줄의 글씨만 뽑아오기
values = lines[0].split(',')
for v in values :
    print(v, end='\t')
print()
print('-'*40)

# 제목 줄 제외한 값들을 반복문으로 처리
for idx in range(1,len(lines)) :
    values = lines[idx].split(',')
    for v in values :
        print(v, end= '\t')
    print()
print('-'*40)
#for x in range(3) :
    #print(lines[x].split(' '))
    #print()


# csv와 유사한 파일 형식이 있음. tsv(tab separated values) 존재 - ML 데이터 셋에 존재
# 분석 기법은 csv와 동일.

#5) csv의 단점인 값들의 식별자를 알기 어려운 문제를 개선한 XML 표기형식(파일형식)
address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ggg.xml'
url = request.urlopen(address)
data = url.read()
print(data.decode('utf-8'))

#csv처럼 읽어온 파일 형식을 분석(파싱parse) 하기 [split()으로 처리하기는 번거로움]
#xml 문자열을 분석해주는 별도 모듈 등장. (표준모듈임. 별도 설치 불필요. 단지 import만 하면됨)

import xml.etree.ElementTree as ET

# 최상위 요소(element) 부터 찾아오기
root = ET.fromstring(data.decode('utf-8'))
print(root)

# student 요소(root)안에 있는 item이라는 이름을 가진 요소를 모두 찾기
items = root.findall('item')
print(items)
print(len(items))

# 각 item 요소 안에 있는 [이름, 나이, 전공, 주소] 요소를 분리하기(태그 이름으로 요소들을 찾아오기)
for item in items :
    name = item.find('name')
    age = item.find('age')
    major = item.find('major')
    address = item.find('address')

    # 각 요소 안에 있는 글씨 데이터 출력
    print(name.text, age.text, major.text, address.text)
print()
print('-'*30)


#6) xml의 불편한 점 등장. 시작, 종료 태그문이 글자수를 많이 차지함. 그래서 등장한 json형식
address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/hhh.json'
url = request.urlopen(address)
data = url.read()
print(data.decode('utf-8'))
print()
print(type(data.decode('utf-8')))
print()

# json 표기 형식의 문자열을 분석하기 위한 모듈 추가. 표준모듈.(설치 없이 import)

import json
# json 모듈의 기능 중 json형식의 문자열을 파이썬의 dictionary 타입으로 변환해주는 기능이 있음 [loads()]
aa = json.loads(data.decode('utf-8'))
print(type(aa))

# 데이터 전체 제목 취득
title = aa['data_title']
print(title)

t_count = aa['total_count']
print(t_count)

items = aa['data']
for item in items :
    print(item['name'], item['age'], item['major'], item['address'])
print()

# 별외. 표준 모듈인 request의 단점. [디코딩 문제(한글깨짐), 예외 처리를 직접 해야함]
try: 
    address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.csv'
    address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aa.txt' # 파일명 오류. url 오류
    url = request.urlopen(address)
    data = url.read()
    print(data)
except:
    print('에러!')
print('여기가 코드가 마지막입니다.')


# 그래서 보통 네트워크 작업에 request는 미흡함. 
# 외부에서 개발된 네트워크 전용 모듈을 사용함. -> requests(외부모듈)

#