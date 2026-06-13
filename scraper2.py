import requests
from bs4 import BeautifulSoup

# 1. 타겟 주소 및 요청
url = "https://quotes.toscrape.com/"
response = requests.get(url)

# 2. 파싱 및 목표 타겟 설정
soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.find_all("span", class_="text")

# 3. SQL 파일 열기
# 'quotes.sql' 파일을 쓰기(w) 모드로 생성한다.
with open("quotes.sql", "w", encoding="utf-8") as file:
    
    # 3-1. 데이터 베이스 생성 sql문(DB명 my_scraping_db)
    file.write("CREATE DATABASE IF NOT EXISTS my_scraping_db; \n")

    # 3-2. 아래의 sql문이 적용될 DB 선언
    file.write("USE my_scraping_db; \n")

    # 3-3. 테이블을 생성하는 sql문 작성(Table명 quotes)
    file.write("CREATE TABLE IF NOT EXISTS quotes (\n")
    file.write("    id INT AUTO_INCREMENT PRIMARY KEY,\n")
    file.write("    content TEXT NOT NULL\n")
    file.write(");\n\n")

    print("=== 스크래핑 및 SQL 구문 생성 시작 ===")

    # 4. 추출 및 SQL INSERT 구문 작성
    for index, quote in enumerate(quotes, start=1):
        quote_text = quote.text
        
        # 명언 내용 중에 작은따옴표(')가 있으면 SQL 문법 에러가 나기 때문에 
        # 작은따옴표를 두 개('')로 변환해야 한다.
        safe_text = quote_text.replace("'", "''")
        
        # 실제 DB에 삽입할 INSERT 쿼리문을 문자열로 만든다.
        sql_line = f"INSERT INTO quotes (content) VALUES ('{safe_text}');\n"
        
        # 파일에 한 줄씩 쓰기
        file.write(sql_line)
        print(f"{index}번 명언 SQL 생성 완료")

print("=== SQL 파일 저장 완료! ===")