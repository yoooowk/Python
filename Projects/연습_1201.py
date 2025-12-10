#Beautiful soup 모듈로 날씨 가져오기
from urllib import request
from bs4 import BeautifulSoup

target = request.urlopen("hppt://www.kma.go.kr/weather/forecast/mid-term-rss3.jsp?stnId=108")

soup=BeautifulSoup(target, "html.parser")
