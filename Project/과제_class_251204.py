# 과제 seoul.weather_2025.xlsx의 칸들 6개를 한번 저장하는 클래스를 설계. 그 값을 출력하는 기능함수 1개 설계

class Weather :
    def __init__(self, month, average_temp, max_temp, min_temp, rain, humid):
        self.month, self.average_temp, self.max_temp, self.min_temp, self.rain, self.humid \
        = month, average_temp, max_temp, min_temp, rain, humid
    
    def show(self):
        print('월', '평균기온', '최고기온', '최저기온', '강수량', '습도')
        print(self.month, self.average_temp, self.max_temp, self.min_temp, self.rain, self.humid, sep='\t')

    def temp_gap(self):
        return self.max_temp - self.min_temp

weather_month1 = Weather('1월', -1.5, 5, -8, 23, 62)

weather_month2 = Weather('2월', 1.2, 8, -5, 30, 60)

weather_month3 = Weather('3월', 6.8, 15, -1, 45, 55)

weather_month1.show()
print()
weather_month2.show()
print()
weather_month3.show()
print()

wemtega1= weather_month1.temp_gap()
print('1월 최대 기온 차이:', wemtega1)
