# 사람이 손으로하던 웹브라우저의 행동을 파이썬 프로그램이 대신수행하도록 자동화 해주는 모듈 selenium

#외부 모듈이니 설치필요 pip install selenium
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('http://www.naver.com')

time.sleep(5)

#검색창에 '스타벅스' 글자입력하기
search_input=driver.find_element(By.CLASS_NAME,'search_input')
#
search_input.send_keys('스타벅스')

time.sleep(5)

#검색버튼을 클릭을 자동화(검색돋보기 누르기)
search_button=driver.find_element(By.ID, 'search-btn')

#버튼클릭 이벤트 발동
search_button.click()

time.sleep(5)

#driver.quit()


