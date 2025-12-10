# 웹 스크랩핑  : 웹 페이지 에서 특정 정보를 추출하는 작업

# 외부 모듈 : requests, beutifulsoup [별도설치 필요]

# 웹 페이지 분석 - 웹 페이지 만드는 문법 존재 HTML, CSS, JavaScript

# 아주 간단한 웹페이지를 만들기. [HTML, CSS, JavaScript 언어 다뤄보기.(web-test)]




# html을 해독해서 그 중에서 내가 원하는 값만 스크래핑

import requests

response = requests.get('https://2017mrhi.github.io/web-test/index.html')
print(response.text)
print()

# 이 html 웹문서를 분석 요소를 찾아서 안에 있는 값을 뽑아내기 [외부모듈 beautifulsoup]
from bs4 import BeautifulSoup

# HTML 분석가 객체 생성
soup = BeautifulSoup(response.text, "html.parser")

# p 요소 모두를 찾아보기
p_list = soup.select('p')
print(len(p_list))

print(p_list[0].string) # 글씨를 찾는 기능(.string)
print(p_list[1].string) 

# id로 찾기 - 이미지 경로 찾기

img = soup.select_one('#kk') # 셀렉트 + _one을 하면 하나만 찾음
print('이미지 경로:', img.get('src')) # src 속성의 값을 얻어오기


# 클래스로 찾기
es = soup.select('.aa')
print(es[1].string)
print()

# 네이버 금융페이지 코스피 지수 스크래핑 (주의. 막 실행하면 안됨)

import requests #웹에서 데이터를 가져오기 위해 requests 사용
from bs4 import BeautifulSoup 

response = requests.get('https://finance.naver.com/sise/')
# print(response.text)
soup = BeautifulSoup(response.text, 'html.parser')

# 웹 문서에서 특정 요소를 찾기
span_element = soup.select_one('#KOSPI_now')

print('코스피지수: ', span_element.string)

#------------------------------------------------------------------------
import requests
from bs4 import BeautifulSoup
response = requests.get('https://nanasalon.com/')
print(response.text)
soup = BeautifulSoup(response.text, 'html.parser')
li_price = soup.select_one('.prd-price').select_one('span') #26100
print(li_price.string)

#------------------------------------------------------------------------
import requests
from bs4 import BeautifulSoup
response = requests.get('https://www.nubizio.co.kr/')
print(response.text)
soup = BeautifulSoup(response.text, 'html.parser')
li_price = soup.select_one('.price').select_one('.sale_text') #39
print(len(li_price))

print(li_price.string)
