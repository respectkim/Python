# 데이터 분석에 많이 사용되는 외부모듈 : numpy, pandas, matplotlib

# 1) numpy : numberic python. 리스트 같은 데이터에 대해 행렬 수학 계산을 해주는 모듈
#1. 일반적인 파이썬의 리스트 연산 특징
aaa = [10, 20, 30]
bbb = [4, 5, 6]

print(aaa)
print(bbb)

# 파이썬의 리스트 데이터를 덧셈하면 수학의 덧셈이 아니라 concat()이 되어 결합됨
ccc = aaa + bbb
print(ccc)
print()

print(len(aaa))
print(len(bbb))
print(len(ccc))
print()
# 위와 같은 리스트의 덧셈 특징을 수학적으로 계산해주는 모듈 사용하면 나중에 ML이나 데이터 분석에 사용할 수 있음
# numpy 모듈 설치 : [pip install numpy]

import numpy as np

# numpy 전용 리스트(배열 array)로 생성
aa = np.array([10,20,30]) # 넘파이 전용 array. ==> np.array(['숫자 배열']) 
bb = np.array([4,5,6])

print(aa)
print(bb)

# numpy 배열과 python 리스트와의 차이점. 산수 덧셈을 하면 배열의 요소끼리 덧셈을 수행함

cc = aa - bb

print(cc)

# np 배열은 본인의 요소 개수(행렬모양 - 2차원)를 볼 수 있는 값을 이미 보유하고 있음. len()를 사용하지 않음
print(aa.shape)
print(bb.shape)
print(cc.shape) # 결과 (3,)로 나옴 np는 행렬을 계산하기 위한 모듈이므로 3열의 값인 (3,)로 나타남, 원래는 행렬 순서로 나타나야하지만 없는 것을 뒤에 두고 표현


# 2차원 배열 (행렬 - 표구조)

aaaa = np.array([[100, 200, 300, 400],[500, 600, 700, 800]])
print(aaaa.shape) # 행열로 표현되므로 (2,4)로 나타남

bbbb = np.array([
    [3,4,5,6], 
    [7,8,9,0]
    ])

print(bbbb.shape)


# 행렬의 수학계산 연산. 각 자리 해당요소의 산술연산
cccc = aaaa + bbbb

print(cccc)

print(cccc.shape) #(2,4)

# 사칙연산 모두 가능

print(aaaa + bbbb)
print(aaaa - bbbb)
print(aaaa * bbbb)
print(aaaa / bbbb)

# 연산할때 주의. 행렬 요소끼리 연산이기에 개수가 다르면... 에러. 
# dddd = np.array([[10, 20, 30, 40], [40, 50, 60]])

# print(aaaa + dddd)

# print(dddd.shape)

print()

print('-'*30)
#---------------------------------------

#2) pandas - 데이터 분석 할 때 n차원 행렬(2차원 구조의 표형태가 가장 흔함)의 구조를 용이하게 만들어주는 모듈(엑셀, csv, tsv 데이터 처리에 용이)

# pandas 외부 모듈 설치 pip install pandas
import pandas as pd

# 1차원의 배열구조를 만들 수도 있음. Series [ 엑셀의 한 컬럼(column) 값 - 세로 줄]
aa = pd.Series(['sam', 'robin', 'hong'])
print(aa)
print()


# 자동 부여되는 인덱스 번호를 원하는 식별자로 변경 가능
bb = pd.Series(['seoul', 'tokyo', 'paris'], index=['korea', 'japan', 'france'])
print(bb)
print()

# 2차원 배열 구조(표구조). DataFrame

cc = pd.DataFrame(
    [['aa', 'bb', 'cc', 'dd'], 
    ['11', '22', '33', '44']]
    )
print(cc)
print()
cc = pd.DataFrame([['aa', 'bb', 'cc', 'dd'],['11', '22', '33', '44']]    )

print(cc)
print()
#key:value 형태의 딕셔너리 타입으로 데이터 프레임을 설정하면 key 식별값이 column의 이름이됨

dd = pd.DataFrame({"aa":[10, 20, 30], "bb":[100, 200, 300], "cc":[1000, 2000, 3000]})
print(dd)

#csv 파일을 읽어와서 데이터 프레임 만들기
ee = pd.read_csv('./files/scores.csv') # 읽어온 결과가 이미 데이터 프레임임
print(ee)

# ff = pd.read_spss('./files/제7회지방선거유권자조사_강의데이터.sav') # 읽어온 결과가 이미 데이터 프레임임


print(ee.head()) # 상위 5줄

print(ee.tail()) # 하위 5줄
print()

# 만약 출력되는 행을 지정해서 보고 싶으면
print(ee.head(3)) # 상위 3줄

# 행렬 모양을 확인할 수 있는 변수가 있음
print(ee.shape) # 첫 행의 제목줄을 제외하고 판단

# 컬럼 명을 확인 가능
print(ee.columns)
print()
# 컬럼명을 변경하여 지정할 수 있음
# ee.columns = ['aa', 'bb', 'cc', 'dd']
# print(ee)

# 데이터프레임의 구조정보를 한번에 알려주는 함수
print(ee.info())
print()

# 특정 컬럼 데이터만 확인 -- 한 컬럼의 Series 확인
print(ee['국어'])
print()

# 국어성적 평균, 영어성적 중의 1등 값(max)
print('kor_average :', ee['국어'].mean())
print('english_maximum :', ee['영어'].max())
print()

# 데이터 분석(숫자데이터)에 많이 사용되는 평균, 최대, 최소값, 개수 등의 계산정보를 한 번에 볼수 있는 기능
print(ee.describe())
print()


# 여러 컬럼을 동시에 보기 - 이중 대괄호 활용 해서 결과를 DataFrame으로 줌
print(ee[['영어','수학']])
print()

# 데이터 프레임에서 특정 줄(row) 데이터 가져오기 -- 첫번째 줄(행 row)
row = ee.loc[0] # 0 번 인덱스의 줄 한 줄을 가져온 것
print(row)
print(type(row))
print()

# 데이터 프레임에서 특정 줄(row) 데이터 가져오기 -- 인덱스번호를 직접 기재
rows = ee.loc[2:5] # 2~5 번 인덱스의 줄 을 가져온 것
print(rows)
print(type(rows))
print()

# 특정 범위 이후 모든 줄을 가져오고 싶을때 -- 끝의 것을 작성하지 않으면 특정 행에서 전부 출력
rows = ee.loc[2:] # 2번 이후의 행의 데이터 출력
print(rows)
print(type(rows))
print()

# 특정 범위 이전의 모든 줄을 가져오고 싶을때 -- 첫번째 것을 작성하지 않으면 특정 행에서 전부 출력
rows = ee.loc[:4] # 4번 이전 행의 데이터 출력
print(rows)
print(type(rows))
print()

# 모든 줄 출력
rows = ee.loc[:] 
print(rows)
print(type(rows))
print()

# 행열 모두를 지정
rows = ee.loc[2:, '이름'] 
print(rows)
print()

# 특정 행과 열을 출력
rows = ee.loc[4:, ['이름', '수학']] 
print(rows)
print()


# 데이터 전처리할 때 용이한 연산 문법
# 예) 모든 국어 점수의 2배를 해야할 때
ee['국어'] = ee['국어'] * 2 # 모든 각각의 요소에 *2 연산 수행. 이를 broadcast 브로드캐스팅 기법
print(ee)
print()

print('-'*30)
#-----------------------
# 엑셀 파일 읽기.

# 예전 버전에서는 xlrd 라는 모듈을 이용해서 엑셀을 읽어들였음
# 현재 버전에서는 openpyxl 라는 모듈을 기본으로 사용함
# openpyxl는 별도 설치 필요 [pip install openpyxl]
# import 안해도 판다스가 openpyxl 모듈을 import 하여 읽어들임


gg = pd.read_excel('./files/scores.xlsx')
print(gg)

print()

# 특정 sheet의 표를 데이터 프레임으로 읽어오기
hh = pd.read_excel('./files/scores.xlsx', sheet_name='Scores')
print(hh)
print()

ww = pd.read_excel('./files/seoul_weather_2025.xlsx')
print(ww)

print(ww.columns)
print(ww['최저기온(°C)'])
print(ww['최저기온(°C)'].max())
print(ww['최저기온(°C)'].min())
print(ww['최저기온(°C)'].mean())
print()
print('-'*35)

#------------------------------------
# 용이한 데이터 분석을 위해 시각화 필요. 이를 위한 모듈

#3) matplotlib 모듈을 사용하면 그래프 그리기 가능
# 숫자 데이터들에 대한 그래프를 쉽게 그려줌 [선 그래프, 막대 그래프, 원 그래프, 산점도 그래프 등을 제공]

import matplotlib.pyplot as plt # pyplot 하위모듈을 사용을 해야함 
#예제1: 하루 동안의 온도 변화 그래프 [ 선 그래프 : plot()]

# 한글 깨지면 한글 글꼴로 지정해야 함
plt.rcParams['font.family'] = 'Malgun Gothic'

# 시간(시)별 온도
hours = [6, 9, 12, 15, 18, 21, 24]           # 그래프의 x 축 데이터 : 독립변수 
temperature = [10, 14, 18, 20, 17, 13, 11]   # 그래프의 y 축 데이터 : 종속변수

#plt.plot(hours, temperature)
# plt.plot(hours, temperature, marker = 'o') # 그래프 표식이 원
# plt.plot(hours, temperature, marker = 'x') # 그래프 표식이 엑스
# plt.plot(hours, temperature, marker = 'v') # 그래프 표식이 세모

plt.plot(hours, temperature, marker = 'o', linestyle = '-') # 그래프 표식이 원, 대시
# plt.plot(hours, temperature, marker = 'o', linestyle = '=') # 그래프 표식이 원
# plt.plot(hours, temperature, marker = 'o', linestyle = ':') # 그래프 표식이 원



# plt.plot(x = hours, y = temperature)

plt.title('하루 동안 온도 변화')
plt.xlabel('시간(시)')
plt.ylabel('온도(°C)')


plt.show()

#------------------------------------------


#예제2: 학생 수학 점수 비교  [ 막대 그래프 ]
# 데이터 준비
students = ["홍길동", "손흥민", "류현진", "박세리"]
scores = [85, 60, 72, 92]

# plt.bar(students, scores, color = 'skyblue')
colors = ['orange', 'green', 'red', 'yellow']
plt.bar(students, scores, color = colors)



plt.title('학생별 수학 점수')
plt.xlabel('학생 이름')
plt.ylabel('점수')
plt.grid(axis='y')
plt.show()

print()

#---------------------
# 예제3: 롯데리아 월별 매출 데이터 시각화  [ 산점도 그래프 ]
# 롯데리아 월별 매출 데이터 준비 (가상)
data = {
    '월': ['1월', '2월', '3월', '4월', '5월', '6월', '7월', '8월', '9월', '10월', '11월', '12월'],
    '매출액(만원)': [4200, 3900, 4500, 4700, 5200, 5800, 6100, 6400, 5900, 5500, 5300, 5000]
}


# 판다스로 딕셔너리를 처리
df = pd.DataFrame(data)
print('롯데리아 월별 매출 데이터 :', df)

plt.figure(figsize=(8,5)) # 가로로 8인치 세로로 5인치 -- 여러개가 그려지는 도화지

plt.scatter(df['월'], df['매출액(만원)'], marker='o', color = 'tomato')
plt.title('롯데리아 월별 매출 변화')
plt.xlabel('월')
plt.ylabel('매출액(만원)')
plt.grid(True)




# 각 점 위에 매출 숫자 표시
for i, value in enumerate(df['매출액(만원)']) :
    plt.text(i, value+50, f'{value}', ha = 'center', fontsize = 10)

plt.show()