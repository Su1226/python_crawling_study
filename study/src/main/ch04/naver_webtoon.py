# selenium 다운로드
# webdriver-manager 다운로드
# 크롬 최신 버전 업데이트
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep

def run():
    try:
        webtoons = {}

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get("https://naver.com")
        sleep(1)  # 페이지 안에서 요소가 선택이 된 이후에 크롤링이 실행되기 때문에 sleep이 필요함.
        # 즉, 페이지를 가져오는 시간이 필요함.
        # 보통 1~2초를 많이 사용함.
        # shortcutArea > ul > li:nth-child(9) > a (웹툰 버튼)
        webtoonButoon = driver.find_element(by=By.CSS_SELECTOR, value='#shortcutArea > ul > li:nth-child(9) > a')
        webtoonButoon.click()
        sleep(1)

        windows = driver.window_handles
        driver.switch_to.window(windows[-1])
        sleep(1)

        webtoonMenu = driver.find_element(by=By.CSS_SELECTOR, value='#menu > li:nth-child(2) > a')
        webtoonMenu.click()
        sleep(2)

        # wrap > header > div.SubNavigationBar__snb_wrap--A5gfM > nav > ul > li > a  // ul 안에 있는 모든 a 태그를 가져옴. (이것 자체가 리스트)
        weekList = driver.find_elements(by=By.CSS_SELECTOR, value='#wrap > header > div.SubNavigationBar__snb_wrap--A5gfM > nav > ul > li > a')
        for week in weekList[1:3]:
            week.click()
            webtoons[week.text] = []
            sleep(1)
            allList = driver.find_elements(by=By.CSS_SELECTOR, value='#content > div:nth-child(1) > ul > li')
            for li in allList:
                driver.execute_script("arguments[0].scrollIntoView()", li)
                titles = li.find_element(by=By.CSS_SELECTOR, value='div > a:nth-child(1)').text
                authors = li.find_element(by=By.CSS_SELECTOR, value='div > .ContentAuthor__author--CTAAP').text
                rating = li.find_element(by=By.CSS_SELECTOR, value='div > div:nth-last-child(1) > span > span').text
                imgs = li.find_element(by=By.CSS_SELECTOR, value='a > div > img')
                imgsUrl = imgs.get_attribute('src')
                webtoonDic = {
                    'title': titles,
                    'author': authors,
                    'rating': float(rating),
                    'imgURL': imgsUrl,
                }
                webtoons.get(week.text).append(webtoonDic)
                sleep(0.1)
            print(webtoons)
        with open('webtoon.json', 'w', encoding='utf-8') as f: # 파일 생성
            json.dump(webtoons, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(e)

# 크롤링은 예외 처리 중요함.
# 규칙을 찾는 것이 중요함.
if __name__ == "__main__":
    run()
