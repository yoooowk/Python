#웹 스크래핑 : 웹페이지에서 특정 정보를 추출하는 작업

#외부 모듈 : requests, beautifulsoup4, [별도설치 필요] New Terminal창에서 pip3. install beautiful4

#웹 페이지를 분석 - 웹 페이지를 만드는 문법 HTML, CSS, javaScript

#아주 간단한 웹페이지를 만들어보기. [html, css, Javascript 언어를 다뤄보기]
import requests
response= requests.get('https://2017mrhi.github.io/web-test/')
print(response.text)
print()

# html 웹문서를 분석.. 요소들을 찾아서 안에 있는 값을 뽑아내기 [외부 모듈 BeautifulSoup]
from bs4 import BeautifulSoup

# HTML분석가 객체를 생성
soup= BeautifulSoup(response.text, "html.parser")

# p요소들 모두를 찾아보기
p_list= soup.select('p')
print( len(p_list) )

print(p_list[0].string)
print(p_list[1].string)

# 아이디로 찾기 - 이미지경로 찾기
img= soup.select_one('#kk')
print('이미지 경로 :', img.get('src')) #src 속성의 값을 얻어오기

# 클래스로 찾기 
es= soup.select('.aa')
print(es[1].string)

#---------------------------

#실습] 네이버 금융페이지 --'코스피 지수' 스크래핑 (주의 .. 막 실행하면 안됨)
import requests
from bs4 import BeautifulSoup

response= requests.get('https://finance.naver.com/sise/')
#print(response.text)
soup=BeautifulSoup(response.text, 'html.parser')

#웹문서에서 특정 요소를 찾기
span_element=soup.select_one('#KOSPI_now')
print('코스피 지수:', span_element.string)


















