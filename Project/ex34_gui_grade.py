# GUI를 이용하여 성적 관리프로그램 만들기

# 1. 사용자로부터 [이름, 국어, 영어, 수학] 점수를 입력 받아야함
# 2. [입력 완료] 버튼을 클릭하면 성적의 총점과 평균을 자동으로 계산하여 데이터를 리스트 박스에 추가해야함
# 3. [입력 취소] 버튼을 통해 입력된 모든 글씨를 일괄 삭제
# 4. 리스트 박스에 항목을 선택하여 삭제하는 기능 [버튼으로 실행]
# 5. 리스트 박스에 등록된 성적 데이터를 csv 파일로 저장하는 버튼


#[5]. 각 버튼이 클릭됐을때 수행할 작업코드를 별도의 함수들로 만들어 버튼에 적용하기 ----------

def clicked_complete() :
    # 각 Entry 위젯에 써있는 글씨를 얻어오기
    name= entry_name.get()
    kor= entry_kor.get()
    eng = entry_eng.get()
    math= entry_math.get()
    
    # 중간확인
    # print(name, kor, eng, math)
    
    # 총점, 평균 계산
    total = int(kor) + int(eng) + int(math)
    print(total)
    average = total/3
    # print(total, average)
    # 주의 모든 사용자 입력은 문자열(str)로 인식

    # 리스트박스에 입력 데이터, 총점, 평균 데이터 추가
    listbox_result.insert(END, f'{name}, {kor}, {eng}, {math}, {total}, {average}') # aaa를 마지막 위치에 추가(END)
    entry_name.delete(0,END) # 0번글씨 부터 끝까지
    entry_kor.delete(0,END)
    entry_eng.delete(0,END)
    entry_math.delete(0,END)
    # clicked_reset()






def clicked_reset() : # Entry 요소에 써있는 글씨 모두 삭제
    entry_name.delete(0,END) # 0번글씨 부터 끝까지
    entry_kor.delete(0,END)
    entry_eng.delete(0,END)
    entry_math.delete(0,END)

    


def clicked_del() : # 리스트 박스에서 선택한 항목의 위치번호를 알아야함
    index = listbox_result.curselection() # 현재 선택된 항목의 인덱스 번호를 튜플로 줌
    print(index) # 튜플의 첫 항목에 내가 선택한 항목 인덱스번호가 있음
    listbox_result.delete(index[0]) # 튜플의 첫번째 항목에 내가 삭제할 번호가 있음. 선택항목이 한개 뿐이라서


import csv

def clicked_save() :
    # 저장할 모든 데이터를 리스트박스에서 가져오기
    all_items = listbox_result.get(0, END) # 0번 줄에서 끝까지 아이템을 가져온다
    print(all_items)
    # 튜플로 되어 있는 각 줄의 데이터를 csv 파일로 저장. csv 전용 표준 모듈 존재
    with open('files/grades.csv','w', encoding='utf-8', newline= '') as file:
        writer=csv.writer(file)

        for row in all_items:
            writer.writerow(row.split(',')) # 한줄 문자열을 콤마 단위로 분리하여 리스트[]로 만들어 csv 파일에 저장하도록







#--------------------------------------------------------------------------------



#[0]. tkinter 모듈추가
from tkinter import *

#[1]. 화면부터 구성
window = Tk()
window.title('성적 처리 프로그램')
window.resizable(False, True)
window.geometry('400x500-200+50')


#[2]. [이름, 국어, 영어, 수학] 성적을 입력하기 위한 위젯 만들기
frame1 = Frame(window, padx=10, pady=10) # 여백
frame1.pack(fill='x')

label_name = Label(frame1, text = '이름', font=('', 14)) # 글꼴, 글자크기, 
label_name.grid(row=0, column=0)
entry_name = Entry(frame1, font=('', 12), width=15) # 15칸 정도 사이즈
entry_name.grid(row=0, column=1, padx=10, pady=10)

label_kor = Label(frame1, text = '국어', font=('', 14)) # 글꼴, 글자크기, 
label_kor.grid(row=1, column=0)
entry_kor = Entry(frame1, font=('', 12), width=15) # 15칸 정도 사이즈
entry_kor.grid(row=1, column=1, padx=10, pady=10)

label_eng = Label(frame1, text = '영어', font=('', 14)) # 글꼴, 글자크기, 
label_eng.grid(row=2, column=0)
entry_eng = Entry(frame1, font=('', 12), width=15) # 15칸 정도 사이즈
entry_eng.grid(row=2, column=1, padx=10, pady=10)

label_math = Label(frame1, text = '수학', font=('', 14)) # 글꼴, 글자크기, 
label_math.grid(row=3, column=0)
entry_math = Entry(frame1, font=('', 12), width=15) # 15칸 정도 사이즈
entry_math.grid(row=3, column=1, padx=10, pady=10)

#[3] 입력 완료, 취소 버튼이 놓이는 영역 만들기
frame2 = Frame(window, padx=10, pady=10)
frame2.pack(fill='x')

btn_complete = Button(frame2, text='입력완료', font=('Gungsuh', 14), command=clicked_complete)
btn_complete.pack(side='left', padx=10, pady=10)

btn_reset = Button(frame2, text='입력 취소', font=('Gungsuh', 14), command=clicked_reset)
btn_reset.pack(side='left', padx=10, pady=10)

# [4]. 리스트박스, 항목 삭제 버튼, csv 파일 저장 버튼
frame3 = Frame(window, padx=10, pady=10)
frame3.pack(fill='x')

listbox_result = Listbox(frame3, font=('', 12), height=5) #5줄 높이
listbox_result.pack(fill='x')

btn_del = Button(frame3, text='항목삭제', font=('Batang', 14), command=clicked_del)
btn_del.pack(side='left', pady=10)

btn_save = Button(frame3, text='csv 파일 저장', font=('Batang', 14), command=clicked_save)
btn_save.pack(side='right', pady=10)


window.mainloop()