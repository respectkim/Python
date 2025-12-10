# 파일 처리(입출력)를 위한 파이썬의 표준 내장함수 open

#1. 파일에 내가 원하는 데이터 저장하기 - 만약 파일명에 경로없이 쓰면, 이 파이썬 파일이 있는 곳과 같은 위치에 만들어짐. (이미 있으면 덮어쓰기, 없으면 생성)
file = open('aaa.txt', 'w', encoding='UTF-8') #mode : 'w': write, 'a':append, 'r':read

file.write('한글도 되나?')

#파일쓰기 작업이 종료되면, 반드시 스트림을 닫아야함. 리소스 낭비

file.close()

#2. 파일 읽기. 파일에서 텍스트 데이터 읽어오기
#file = open('aaaa.txt', 'r', encoding='UTF-8') # 파일명이 없으면... 못 읽어오기에.. 만들어주지 않고... 안 읽어짐.

# contents = file.read()

# print('파일로부터 읽은 텍스트: ', contents)
# file.close()
# print()

#3. 파일 이어쓰기. append() mode
file = open('bbb.txt', 'a', encoding='UTF-8')

file.write('apple')
file.write('banana')
file.write('orange')

file.close()

file = open('ccc.txt', 'a', encoding='UTF-8')

file.write('apple\n') 
file.write('banana\n')
file.write('orange\n')

file.close()


#(응용) 사용자로부터 한줄 리뷰를 계속 입력받아. 파일에 저장. 단, 'quit'을 입력하면 입력 종료
file = open('ddd.txt', 'a', encoding='UTF-8')

while True:
    message = input('리뷰입력 :')
    if message == 'quit' or message == '그만':
        break
    file.write(message+'\n')

file.close()
# ----------------------------------------

# 4. 파일 경로에 폴더명 써보기
file = open('files/aaa.txt', 'w') # files 폴더 안에[만약 files라는 폴더가 없다면 에러발생. 폴더(디렉토리는 자동으로 만들어주지 않음)]
file.write('nice to meet you')
file.close()
# files 폴더를 직접 만들면 되지만 실제 이 프로그램이 실행되는 환경은 pc가 아니라. 사용자 pc임
# 그래서 파이썬에서 시스템의 폴더를 만들거나 삭제할 수 있음. 이를 위한 라이브러리(모듈)가 존재함. os 라는 이름의 모듈

# 경로를 지정할때, 상대경로.('..' 상위 폴더를 지칭하는 경로)
file = open('../aaa.txt', 'w')
file.write('have a good day')
file.close()

# 경로를 모두 현재 위치를 기준으로 한 경로만 해봄. 이런 경로를 상대 경로라고 함
# 특정 경로를 풀네임으로 지정할 수 있음. 절대 경로라고 부름

# file = open('c:\\aaa.txt', 'w') #Permission denied: 'c:\\aaa.txt' # c드라이브에 접근 가능할 수 없는 사용자 계정이므로
file = open('c:\\Users\\Admin\\aaa.txt', 'w') #
file.write('aaaa')
file.close
# 경로에 대한 학습은 추후에 배울 모듈 수업에서 다시 다룰것임.
#------------------------------------

#5. 문자열 중 여러줄 문자열 ['''] 이것도 당연히 한번에 쓰기 가능
file = open('files/bbb.txt', 'w')
data = ''' \
안녕하세요.
여러줄의 데이터를 써봅니다.
줄바꿈이 될까요.
This is multiple line message.
'''
file.write(data)
file.close()


#6. 보통 프로그램에서 저장할 데이터들은 리스트와 같은 형태로 다루어지는 경우가 많음.
# 리스트 데이터 저장. 쉽게 보기 위해 한 줄에 리스트 요소 하나씩 저장되도록
names = ['강중구, 김종경, 유지희, 최준영']
print(names)

# 데이터를  원하는 형태로 전처리
new_names = map(lambda s :s+'\n', names)
new_names = list(new_names)
print(new_names)

file = open('files/902호 학생들', 'w', encoding='UTF-8')
#file.write(names) # 에러. 안뜸. 문자열을 출력

file.writelines(names) # 해당 표현(writelines) 리스트 등 여러개의 데이터를 하나씩 출력. 줄바꿈을 자동으로 해주지 않음 [해결은 원본 데이터들에 줄바꿈 문자를 추가해서 저장]
file.close
print()

#-------------------------------------------------
#7. 파일 다룰때 주의할 점. close()를 못할 수 있음. 인간이기 때문에. 실수 발생.
# 이를 보완하는 특별한 키워드 등장. with 키워드

with open('ggg.txt', 'w') as file:
    file.write("Hello python")
#close()를 안해도 자동으로 with 영역이 종료되면 file 객체에게 close()를 요청해줌



#8. 아주 긴 파일을 읽어와서 출력
with open('files/long story.txt', 'r', encoding='UTF-16') as file: # 인코딩 포맷으로 사용되는 것들. 'utf-8', 'utf-16', 'cp949'(ansi), 'euc-kr'
    contents = file.read() # 모든 글씨를 하나의 문자열로 읽어오기
    print(contents)

print("-"*35)


#9. 대량의 데이터를 파일로 부터 읽어서 분석하려면 대부분의 경우 한 줄 단위로 처리함
# 그러려면 .split('\n')을 통해 한 줄 단위로 분리하여 리스트로 만들어 처리
# 이 작업이 번거로워서 다행히 file 객체가 이미 한 줄 단위씩 읽어오는 기능함수 존재

with open('files/short story.txt', 'r', encoding='utf-8') as file :
    line = file.readline() # 한줄읽기
    print('첫번째 줄 문자열: ', line)
print('-'*35)
print()

#10.
# 데이터 분석을 하려면 데이터셋(data set)파일들을 많이 읽어와야함. 보통 이 파일은 엑셀형태가 많음
# 엑셀파일을 읽어서 데이터를 분석하는 경우 많음. 이를 시도했으나 
# 엑셀, 한글 등의 파일은 데이터 외에 추가 정보를 보유하므로 그대로 읽어지지 않음
# 파이썬의 표준 함수 중 엑셀파일을 읽을 수 있는 기능함수 없음
# 외부 라이브러리중에는 존재. 보통은 이를 사용. pandas 라이브러리에 엑셀 파일을 쉽게 읽어오는 기능 존재

# 대부분의 분석할 데이터는 표형태를 띔 (행 row -열 column 구조)
# 이를 위해 등장한 데이터 표기형식(csv, xml, json)
with open('files/member.csv', 'r', encoding= 'utf-8') as file :
    #contents = file.read() # 통으로 한번에 모두 읽어오면 분석할때 짜증
    # 보통의 표형태 데이터 구조는 한 줄에 한 아이템에 정보들이 존재
    # 그래서 한 줄 단위로 읽어서 처리
    cnt = 0
    for line in file : # 자동으로 readline() 하면서 반복수행함
        print('한줄데이터', line)
        if cnt == 0 :
            cnt +=1
            continue

        #  한줄 안에 있는 여러개의 데이터를 분리해서 취득하기. csv-분석(parse)
        data_list = line.split(',')
        print(data_list)
        print('이름 :', data_list[0])
        print('나이 :', data_list[1])
        print('주소 :', data_list[2])                
        
        # 인덱스 번호로 칸의 의미를 해석하기 불편 == 리스트의 요소를 분해하여 변수 대입
        name, age, address = data_list
        print('이름 :', name)
        print('나이 :', age)
        print('주소 :', address)                

        name, age, address = line.split(',')
        print('이름 :', name)
        print('나이 :', age)
        print('주소 :', address)                

        # 만약 나이를 1 증가시킨 값을 출력하고 싶으면
        print('이름 :', name)
        print('나이 :', int(age)+1) # 이럴 경우 에러 헤드에 위치한 '나이'도 인트화 하려고 하는데 이건 되지 않음
        print('주소 :', address)     
        print()           
        # 제대로 하려면
        print('나이 +1', "-"*10)
        print('이름 :', name)
        if age.isdigit() :
            print('나이: ', int(age)+1)
        print('주소', address)

#[추가!] mode 지정할 때 '+' 기호:?

# 1) w+. 읽기, 쓰기 모두 전부 가능 - 덮어쓰기, 기존 데이터를 모두 지우고 작성
with open('files/ggg.txt', 'w+', encoding='utf-8') as file:
    file.write('new data,,,.....')
    # 파일커서의 위치가 글씨의 마지막에 있어서 그냥 읽으면 이후 데이터가 없음
    file.seek(0) # 커서를 처음 위치로
    contents = file.read()
    print(contents)


# 2) a+(읽기, 쓰기, ~ 이어붙이기)
with open('files/ggg.txt', 'a+', encoding='utf-8') as file:
    file.write('새로운 데이터 1!!@@@@')
    file.seek(0)
    print(file.read())

# 3) r+(읽기, 쓰기, ~덮어쓰기. 단, w+와 다르게 전체를 지우고 쓰지 않음. 처음부터 덮어서 씀)
with open('files/ggg.txt', 'r+', encoding='utf=8') as file :
    file.write('덮어쓰기')
