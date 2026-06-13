import requests
from bs4 import BeautifulSoup

# 1. 데이터를 가져올 타겟 웹사이트 주소
url = "https://quotes.toscrape.com/"

# 2. 웹 서버에 페이지 정보 요구 요청 보내기
response = requests.get(url)

# 3. 서버가 던져준 HTML 문서를 파이썬이 분석하기 좋게 파싱
soup = BeautifulSoup(response.text, "html.parser")

# 4. 목표 타겟 설정: 정돈된 문서에서 '명언 텍스트'가 담긴 태그(<span class="text">) 찾아서 뽑아내기
quotes = soup.find_all("span", class_="text")

# 5. 뽑아낸 명언들을 하나씩 깔끔하게 화면에 출력하기
print("=== 오늘의 명언 스크래핑 결과 ===")
for quote in quotes:
    print("-", quote.text)