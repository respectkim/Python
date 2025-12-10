from tkinter import * # 이미지를 보여주는 위젯은 없음. 대신, label 위젯에 text='' 대신 image = ''로 이미지를 보여줌

window = Tk()

# 이미지 파일의 경로를 써야해서, 현재 프로

# 이미지 파일을 읽어서 파이썬에서 사용할 수 있는 객체로 만들어주는 클래스를 이용
img = PhotoImage(file='image/ms18.png').subsample(2) # 해상도를 줄여야 사이즈도 줄어듬. 2배 줄이기(=>subsample(2))
# img = PhotoImage(file='Project/image/paris.jpg') # tkinter의 PhotoImage()는 png, gif만 가능. jpg 사용불가

label = Label(window, image=img)
label.pack()

# jpg 이미지를 보여주고 싶다면 외부라이러리 추가(pillow [PIL 파이썬 이미지 라이브러리 후속판])
# 설치 = pip install pillow 

# pillow library 사용
from PIL import Image, ImageTk #Image는 이미지 객체를 가져오는 파일(jpg도 허용), ImageTk: Tkinter에서 PIL Image를 사용할 수 있도록 해줌


# PIL을 이용하여 이미지 파일 불러오기
pil_image = Image.open('image/paris.jpg') 
# 이미지 사이즈를 변경 가능
pil_image = pil_image.resize((300, 200), Image.LANCZOS) # 튜플 타입으로 너비, 높이 지정. 
# LANCZOS 사이즈 조절할때 이미지 품질 => 설정값. 외우는 것이 아니라 별도의 설정값도 검색해서 찾으면 됨 


# pil_image를 Label 위젯에서 인식 못함. 그래서 변환을 해야함
img2 = ImageTk.PhotoImage(image=pil_image)
# 이미지를 보여주는 Label 객체 생성하면 이미지를 생성
label2 = Label(window, image=img2)
label2.pack()

# 버튼 클릭 시 이미지 변경
# 버튼 클릭할때, 변경할 이미지도 미리 준비해놓기
pil_image=Image.open('image/newyork.jpg')
pil_image=pil_image.resize((300,200),Image.LANCZOS)
img3 = ImageTk.PhotoImage(image=pil_image)


def aaa():
    img = label2.cget('image')
    if img == str(img2) :
        label2.configure(image=img3)
    else:
        label2.configure(image=img2)

btn = Button(window, text='change image', command=aaa)
btn.pack()

window.mainloop()