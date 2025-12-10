# 외부모듈에 대한 이야기---파이썬팀이 아닌 개인 또는 회사에서 별도로 개발한 파이썬 코드들의 집합체(머듈)

#파이선팀에서 개발한 모듈이 아니기에 파이썬 설치 할때 같이 설치되어 있지않음

#그래서 사용하려면, 그 모듈을 다운로드후 import해서 사용해야함
#이를 외부모둘을 서버에 가지고 있으면서 필요할때 컴푸터에 설치해주는 도루(프로그램) : pip(package installer for python)-cli설치도구



#1. requests -- utf-8 자동디코딩, 자동예외처리, json 모듈이 이미 연동되어 있음. http 요청 작업이 용이함. 쿠키, 세션, 파일업로드 등 많은 작업들이 편하게 구현가능.
#설치방법) vscode에서 터미널(cmd) 창을 열고 설치 명령어 입력
# >> pip3 install requests(모듈명)

#설치완료 되었으면 마치 표준모듈처럼 import 해서 사용
import requests

address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.txt'
response=requests.get(address) #서버의 데이터의 요청한 결과정보를 가진 객체를 리턴
#응답객체 response를 통해 데이터와 상태 정보를 알수 있음
print('응답코드번호:', response.status_code)
print('읽어들인데이터:')
print(response.text)
print()

#json 모듈기능도 이미 포함한 상태
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/hhh.json'
response=requests.get(address)
print(response.status_code)
print(response.text)


aa=response.json()  #알아서  json문자열을 분석하여 dictionary로 ...
print(aa['data_title'])
print(aa['total_count'])
print(aa['data'][0]['name'])
print('-'*30)
print()

#[간단하게 open api 실습] 영화진흥위원회 open api 데이터 다루기...키발급

#조회하고자하는(어제) 날짜가 고정되면 안됨. 변수이여야 함..
#날짜 모둘을 이용하여 오늘의 날짜를 얻어오기

import datetime

now=datetime.datetime.now() #이거는 오늘
#'yyyymmss'형식만들기
yesterday=str(now.year)+str(now.month) + str(now.day)
print(yesterday)
yesterday="{:04d}{:02d}{:02d}".format(now.year, now.month, now.day)
print(yesterday)

#yesterday
yesterday=now.strftime('%Y%m%d')
print(yesterday)

#now.replace(day=now.day-1) #1-1==> 0일
#날짜의 차를 계산해주는 객체가 존재함
now=now-datetime.timedelta(days=1)

yesterday='20251130'  #yyyymmdd형식
address='http://www.kobis.or.kr/kobisopenapi/webservice/rest/boxoffice/searchDailyBoxOfficeList.json?key=400c256c558d82e74efc2e839bf49930&targetDt=' + yesterday
response=requests.get(address)
print(response.status_code)
print(response.text)

aa=response.json()
print(aa['boxOfficeResult']['boxofficeType'])

items=aa['boxOfficeResult']['dailyBoxOfficeList']
for item in items:
    rank=item['rank']
    movie_name=item['movieNm']
    open_date=item['openDt']
    audience_acc=item['audiAcc']
    print('랭킹:', rank)
    print('제목:', movie_name)
    print('개봉일:', open_date)
    print('누적관객수:', audience_acc)  
    print('~'*20)
print()