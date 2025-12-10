# python desktop GUI 만들기

# 표준모듈인 tkinter 사용. [toolkit interface]

from tkinter import * # [*] tkinter 모듈 안에 있는 모든 클래스, 함수, 변수, 상수를 import하는 것, 단 하위모듈은 못가져옴. 예를들어 urllib안에 있는 request 모듈을 못 가져옴

# GUI 화면을 구성하는 구성요소들을 tkinter에서는 위젯이라고 부름

# 위젯종류

#1. 컨테이너용 위젯 [다른 위젯을 담기위한 위젯] : Tk(), Frame() ,,,

#2. 단순위젯 : Label, Button, Entry ,,,

# GUI 프로그램의 제작 프로세스는 최상위 위젯을 만들고 그 안에 원하는 위젯을 배치 관리자를 통해 배치하면 됨

# 1] 최상위 윈도우 창 객체 생성
window = Tk()

# 화면구성은 최상위 위젯의 mainloop() 요청 전에 추가해야 함
#3] 윈도우 창의 제목 설정
window.title('this is python gui')

# 4] 윈도우 창 크기 설정
window.geometry('400x500+200+50') # 너비x높이+x축+y축 [+왼쪽부터, +위쪽부터]
# window.geometry('400x200-100+50') # 너비x높이+x축+y축 [-오른쪽부터, +위쪽부터]
# window.geometry('400x200-100-50') # 너비x높이+x축+y축 [-오른쪽부터, -아래쪽부터]


# 5] 창크기 조절 금지
window.resizable(False, True) # --> 너비는 조절 금지, 높이는 조절 허용 : 파리미터 순서대로 적용
window.resizable(height=False)  # -> (너비는 조절 허용)높이는 조절금지 : 파라미터를 언급하여 적용
window.resizable(height=0)  # -> 너비는 조절 허용, 높이는 조절 금지 : 0,1을 사용해서 적용

# GUI window 창에는 print() 로 출력이 안됨. 글씨를 보여주는 위젯을 만들어서 배치해야함. 위젯(구성요소)을 만들어서 그 안에 글씨를 쓰고 window에 배치

#6] Label
label = Label(window, text='Hello Python GUI') # 이 위젯이 붙을 컨테이너 위젯 지정, 보여줄 글씨 지정
# 라벨을 적정한 위치에 배치해주는 기능 pack() :
label.pack()

# 글씨를 하나 더 보여주려면 또 다른 label 위젯 필요
label2 = Label(window, text='nice to meet you', bg='yellow', fg='blue') # bg 배경, fg(forground) 폰트색
label2.pack()

# 사이즈를 지정하기
label3 = Label(window, text='안녕하세요', bg='black', fg='white', width=10, height=3) # 너비 10글자, 높이 3글자
label3.pack()

# 폰트 지정하기
label4 = Label(window, text= 'Have a good day. 반가워요', font='Times 20 bold italic') #폰트 지정시 글꼴,  크기, 볼드체, 이탤릭
label4.pack()
#7] 버튼 추가
def aaa():
    print('클릭이 됐습니다.')


btn = Button(window, text= '눌러주세요', padx=10, pady=10, command=aaa) # 패딩(pad) x축과 y축. 버튼의 x축과 y축에 여백추가. #command 버튼 클릭시 실행될 함수 이름만 기재. [command의 함수는 버튼보다 먼저 정의되어 있어야함] 
btn.pack()

# 버튼 클릭할때 출력되는 라벨 글씨 변경
label5 = Label(window, text='hello world')
label5.pack()


num=0
def bbb() :
    global num
    num=num+1
    label5.config(text='clicked button!! :' + str(num))

btn2 = Button(window, text='change text', command=bbb)
btn2.pack()





#9] Entry 사용자로부터 한줄 텍스트를 입력받는위젯
entry = Entry(window)
entry.pack()

# 버튼 클릭할때 Entry에 써있는 글씨를 Label에 보여주기

def ccc() :
    value = entry.get()
    label6.config(text=value)

btn3 = Button(window, text='입력완료', command=ccc)
btn3.pack()

label6 = Label(window, text='')
label6.pack()

#10] 여러줄 입력이가능한 위젯
text = Text(window, width=30, height=3)
text.pack()


#11] 버튼 클릭할때 경고창 보이기

from tkinter import messagebox # 하위모듈을 임포트



def ddd():
    value = text.get('1.0', END) # 1.0 : 첫번째줄(1)의 첫번째칸(0)에서 부터 끝까지(END) 값을 읽어와라
    messagebox.showinfo('메시지 값', value) # 알림창의 제목, 메시지


btn4 = Button(window, text='메시지 읽기', command=ddd)
btn4.pack()




# 2] 최상위 윈도우가 화면에 보여지며 사용자의 마우스 이동, 클릭, 버튼클릭 같은 이벤트 처리를 무한히 지속적으로 수행하도록 요청하면 화면에 윈도우가 보임
window.mainloop()