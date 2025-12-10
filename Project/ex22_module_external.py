# 외부 모듈 - 파이썬 팀이 아닌 개인, 회사에서 별도로 개발한 파이썬 코드들의 집합체(모듈)
# 파이썬 팀에서 개발한 것이 아니기에 파이썬 설치할때 같이 설치되어 있지 않음
# 그래서 사용하려면 그 모듈을 다운로드하여 컴퓨터에 설치후 import 해서 사용해야함
# 이를 외부모듈을 서버에 가지고 있으면서 필요할때 컴퓨터에 설치해주는 도구(프로그램) : pip(package installer for python) : CLI 설치 도구


#1. requests - 자동 디코딩(utf-8), 자동 예외 처리, json 모듈이 이미 연동되어 있음. http 요청 작업이 용이함. 쿠키, 세션, 파일업로드 등 많은 작업이 편하게 구현가능 
# 설치방법) vscode에서 터미널(cmd, 명령프롬프트) 창을 열고 설치 명령어 입력
# > pip3 install 모듈명
# 설치 완료되었으면 마치 표준모듈처럼 import 해서 사용

import requests

address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.txt'
response = requests.get(address) # 서버의 데이터의 요총한 결과정보를 가진 객체를 리턴
#응답객체 response를 통해 데이터와 상태정보를 알 수 있음
print('응답 코드 번호:', response.status_code)
print('읽어드린 데이터 :')
print(response.text)
print()

# json 모듈 기능도 이미 포함한 상태

address = 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/hhh.json'
response = requests.get(address)
print(response.status_code)
print(response.text)

aa = response.json() # 알아서 json 문자열을 분석하여 dictionary로 만들었음
print(aa['data_title'])
print(aa['total_count'])
print(aa['data'][0]['name'])
print('-'*30)
print()


# open api 실습 영화진흥위원회꺼 open API 데이터 다루기
# 조회날짜(어제)가 고정되면 안됨 변수여야함. 변수여야함
# 날짜 모듈을 이용하여 오늘의 날짜를 얻어오기

import datetime

now = datetime.datetime.now() #오늘
# 날짜의 차를 계산해주는 객체 존재
now = now - datetime.timedelta(days=1) #어제

# 'yyyymmdd'를 만들기 위해서
yesterday = str(now.year) + str(now.month) + str(now.day)
print(yesterday)
yesterday = "{:04d}{:02d}{:02d}".format(now.year, now.month, now.day)
print(yesterday)
# yesterday = '20251130'

# now.replace(day = now.day-1) # 0일, 에러

yesterday = now.strftime('%Y%m%d')
print(yesterday)
print()

address = 'http://www.kobis.or.kr/kobisopenapi/webservice/rest/boxoffice/searchDailyBoxOfficeList.json?key=a53259842bff1fea423a0b384a9ce3dc&targetDt=' + yesterday
response = requests.get(address)
print(response.status_code)
print(response.text)
print()
aa = response.json()
print(aa['boxOfficeResult']['boxofficeType'])

items = aa['boxOfficeResult']['dailyBoxOfficeList']
for item in items :
    rank = item['rank']
    movie_name = item['movieNm']
    open_date = item['openDt']
    audienc_acc = item['audiAcc']

    print('랭킹:', rank)
    print('제목:', movie_name)
    print('개봉일:', open_date)
    print('누적관객수:', audienc_acc)
    print('~'*20)
print()    


# 명절이 있는 달의 한국영화와 외국영화의 누적 관객수 비교
# 흔히 명절이 있는 달은 국내 영화의 약진을 점침
# 과연 그럴까.

movie_address = 'http://kobis.or.kr/kobisopenapi/webservice/rest/boxoffice/searchWeeklyBoxOfficeList.json?key=a53259842bff1fea423a0b384a9ce3dc&targetDt=20251130&weekGb=0'
response = requests.get(movie_address)
print(response.status_code)
print(response.text)
print()
bxof = response.json()
print(bxof)


# for item in items :
#     name = item['movieNm']
#     audience_count= item['audiCnt']
#     print()
#     print('제목 :', name)
#     print('관객수 :', audience_count)


# items = bxof['boxOfficeResult']['weeklyBoxOfficeList']
# movie_totals = {}
# for day in range(20251130,20251100,-7) :
#     movie_address = 'http://kobis.or.kr/kobisopenapi/webservice/rest/boxoffice/searchWeeklyBoxOfficeList.json?key=a53259842bff1fea423a0b384a9ce3dc&weekGb=0&targetDt='+ str(day)
#     response = requests.get(movie_address)
    
#     for item in items :
#         name = item['movieNm']
#         audience_count= item['audiCnt']
    
#         if name not in movie_totals :
#             movie_totals[name] = 0
#         movie_totals[name] += int(audience_count)
#         print()
# print('영화별 월간 누적 관객수')
# for movie, total in movie_totals.items() :
#     print('제목 :', movie)
#     print('누적관객수 :{:,}'.format(total))
#     print()        



from datetime import datetime, timedelta
import requests

movie_totals = {}

#1. 월말 날짜를 datetime으로 설정
current = datetime(2025, 11, 30)

#2. 필요한 만큼 7일씩 줄여가며 루프
while current >= datetime(2025, 11, 1) :
    target = current.strftime("%Y%m%d") # yyyymmdd 문자열로 변환

    movie_address = (f'http://kobis.or.kr/kobisopenapi/webservice/rest/boxoffice/searchWeeklyBoxOfficeList.json?key=a53259842bff1fea423a0b384a9ce3dc&weekGb=0&targetDt={target}')

    response = requests.get(movie_address).json()
    items = response['boxOfficeResult']['weeklyBoxOfficeList']

    for item in items :
        name = item['movieNm']
        audience = int(item['audiCnt'])

        if name not in movie_totals:
            movie_totals[name] = 0

        movie_totals[name] += audience

    # 7일 빼기 (핵심!)
    current -= timedelta(days=7)

    # 3. 전체 누적 출력
for movie, total in movie_totals.items():
    print(movie, total)