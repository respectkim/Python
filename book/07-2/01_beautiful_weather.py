# 모듈 읽기
from urllib import request
from bs4 import BeautifulSoup

# urlopen() 함수로 기상청의 전국날씨 읽기
target = request.urlopen('https://www.kma.go.kr/repositary/xml/fct/mon/img/fct_mon1rss_108_20251127.xml')

# BeautifulSoup을 사용해 웹페이지 분석
soup = BeautifulSoup(target, 'html.parser')

# location 태그 찾기
print('지역:', target.select("local_ta_name").string)
