import csv  # 엑셀(CSV) 저장을 위한 내장 라이브러리 불러오기
import requests
from bs4 import BeautifulSoup

# 1. 타겟 주소 및 요청
url = "https://quotes.toscrape.com/"
response = requests.get(url)

# 2. 파싱 및 목표 타겟 설정
soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.find_all("span", class_="text")

# 3. 엑셀(CSV) 파일 열기
# 'quotes.csv'라는 이름으로 파일을 만들고, 'w'(write, 쓰기) 모드로 연다.
# newline=''은 줄바꿈이 이중으로 들어가는 것을 막아주고, encoding='utf-8-sig'는 한글/특수문자가 엑셀에서 깨지지 않게 해준다.
with open("quotes.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    # 엑셀 파일의 맨 첫 줄(헤더/컬럼명)을 작성핟다.
    writer.writerow(["번호", "명언 내용"])

    print("=== 스크래핑 및 엑셀 저장 시작 ===")

    # 4. 추출 및 데이터 쓰기
    for index, quote in enumerate(quotes, start=1):
        quote_text = quote.text
        print(f"{index}. {quote_text}")  # 터미널에도 진행 상황 출력

        # 엑셀 파일에 한 줄씩 데이터를 넣는다.
        writer.writerow([index, quote_text])

print("=== 엑셀 파일 저장 완료! ===")