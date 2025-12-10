# 프로그램에서 사용하는 대부분의 데이터는 문자열인 경우가 많음.
# 문자열 연산자 와 기능함수들..

# 문자열 연산자 3개

#1. + 결합 연산자
print("aaa" + "bbb")
#2. * 반복 연산자
print("nice"*5)
#3. [] 인덱싱/슬라이싱 연산자
s= "Hello world"
print( s[2] ) # 2번 인덱스 위치의 문자 1개를 취득
print( s[2:8]) #2~8번 전까지 (2~7)
print( s[2:]) # 2~ 끝까지
print( s[:5]) # 시작~4번까지
print( s[-2]) # 뒤에서 2번 위치..
print()

# 문자열의 길이(length)[글자수]를 알려주는 파이썬의 내장함수
a= len(s)
print('글자수 : ', a)
print()

# 문자열 데이터가 가진 유용한 기능함수
#1) "ㅁㄴㅇㄹ".format() -- 특정 서식 모양으로 문자열을 만들어주는 기능
#2) upper(), lower() -- 대소문자 변환 기능
print("Hello".upper()) #-- 출력하면 대문자
print("HELLO".lower())

# 문자열을 변수에 대입하여 저장하면 변수명으로 기능 사용가능
word = 'Machine Learning'
print( word.upper())
print( word.lower())

#[중요!] 원본 기능을 사용하더라도 원본 문자열은 변경되지 않음
# 원본 문자열은 변경되는 것이 아님
s= word.upper()
print(word)

#3) .strip() 문자열의 양 옆에 공백을 제거하는 기능
word= '      Hello      '
print("[",word,"]")
print("[",word.strip(),"]")
# 검색어 비교 및 아이디 비교 작업할때 필수로 공백 제거 후 비교함
print( word == 'Hello')
print( word.strip() == 'Hello')
k = word.strip()
print(k)
print()
#글자 양 끝에 있는 공백을 제거하는 함수임. 글자내에 있는 공백은 제거하는 것이 아님

# 4) "".find() : 특정 문자의 인덱스 번호 위치를 찾아주기.
s = 'Hello world. android. ios. ai, world'
print( s.find( 'world') ) # 찾은 글씨의 첫번재 글자 인덱스 번호 [6]
print( s.find( 'ANDROID') ) # 대소문자는 다른 글자 [못찾으면 -1]
# 같은 문자가 여러개일 경우 앞에서 부터 검색하므로 앞에 번호 찾고 기능 멈춤
# 만약 뒤에있는 문자도 찾으려면 추가 find
idx= s.find('world') #6 
print(type(idx))
print( s.find('world', idx+1)) # 앞에 찾은 글씨 인덱스 번호 다음부터 다시 찾아라

# 5) in 연산자. [기능함수가 아니라서 괄호()가 붙지 않음] -- 특정문자가 그 문자열 안에 있는지 여부(True/False)를 알려주는 연산자
print( "world" in s) #s라는 변수가 가진 문자열 안에 'world'라는 글씨가 있나요?
print( "WORLD" in s) #s라는 변수가 가진 문자열 안에 'WORLD'라는 글씨가 있나요?
print("WORLD" in s.upper())


#6) replace -- 글자 바꿔치기
s = 'Hello world. nice world. good world'
# world 글자들을 python 이라는 글씨로 변경해서 출력
print(s.replace("world", "python"))
print(s)
# 대소문자는 다른 것이라고 생각함
print(s.replace("WoRLd", "coding")) #바꿀 글씨가 없으면. 원래 글씨 그대로 출력됨
# 대소문자 상관없이 찾아서 바꾸고 싶다면
print(s.replace("WoRLd".lower(), "coding"))
print()

# replace를 이용하면 글씨 사이의 공백 문자(띄어쓰기) 제거 가능
aa =  s.replace(" ","")
print(aa)

s =  s.replace(" ","")
print(s)


# 비속어 걸러내기.
s=s.replace("Fuxx", "^^")
print()
print()
print()


#7) .split(): 특정 문자를 기준으로 문자를 나누어서 [리스트: 여러데이터를 한번에 가지는 변수]로 만들어주는 기능함수 
aaa=[10, 20, 30, 40]
print(aaa)

csv='sam,20,seoul' #csv = 콤마로 구분된 값
aaa = csv.split(',')
print(aaa)
print(aaa[0])
print(aaa[1])
print(aaa[2])
print(type(aaa))
print()

#8) isXXX() 기능함수들.
#8.1] 알파벳으로만 이뤄졌는가?
print("Hello".isalpha())
print("Hello123".isalpha()) #False
print("안녕하세요".isalpha()) #True
print()

#8.2] 숫자로만 이뤄졌나요 (숫자 + 로마숫자 + 윗첨자)
print("1234".isnumeric()) #True
print("1234abc".isnumeric()) #False
# int() 형변환이 가능한지 알 수 있음
print("2.54".isnumeric()) #False. [.]은 특수문자
print("3030       ".isnumeric()) #False. [.]은 특수문자
print("3030       ".strip().isnumeric()) #True. -> 스트립을 먼저한 뒤의 값을(앞 뒤의 공백을 제거하고) 이게 숫자로 되어 있니?
print("Ⅳ".isnumeric()) #True. 로마숫자도 숫자로 봄
print("4²".isnumeric()) #True. 윗 첨자 숫자 
print()

#8.3] 로마자 제외된 숫자만 허용(아라비아, 윗첨자까지만 허용)
print("1234".isdigit()) #True
print("acdd".isdigit()) #False
print("Ⅳ".isdigit()) #False. 로마자는 숫자로 보지 않음
print("4²".isdigit()) #True. 윗 첨자는 숫자 
print()

#8.4] 허용아라비아 숫자만 허용(isdecimal)
print("1234".isdecimal()) #True
print("acdd".isdecimal()) #False
print("Ⅳ".isdecimal()) #False. 로마자는 숫자로 보지 않음
print("4²".isdecimal()) #False. 윗 첨자는 숫자로 보지 않음
print()

#8.5] 알파벳과 숫자로만 이뤄져있는가. (특수문자 제외) (isalnum)
print("Hello1234".isalnum()) #T
print("Hello1234!!".isalnum()) #F
print("Hel   lo1234".isalnum()) #F
print()

#8.6] 모두 소문자인가 (띄어쓰기는 상관 없음)
print("Hello 1234".islower()) #F
print("hello 1234".islower()) #T
print("ㅇello 1234".islower()) #T
print("알llo 1234".islower()) #T
print()

print("알llo 1234".isupper()) #T
print()



#9] count() : 문자열 안에 특정 단어가 몇개인지 알려주는 기능함수
message = "EDA = () : 탐색적 데이터 분석. data를 다양한 각도에서 관찰하고 이해하는 첫번째 단계. 시각화와 통계적 기법을 사용하여 Data를 분석합니다."

print('data라는 문자의 개수 :', message.count('data'))
print('data라는 문자의 개수 :', message.lower().count('data'))

# 위 9개 말고도 문자열에는 많은 기능이 있음. 
# 나머지는 필요할때 검색하여 사용