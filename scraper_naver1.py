import re
import time
from bs4 import BeautifulSoup
import requests

# 1. 네이버가 로봇으로 의심하지 않도록 브라우저 신분증(User-Agent) 설정
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# 2. 네이버 뉴스 가장 많이 본 뉴스(종합) 랭킹 주소
url = "https://news.naver.com/main/ranking/popularDay.naver"

print("=== 네이버 뉴스 랭킹 스크래핑 시작 ===")

# 2. 요청 전송
response = requests.get(url, headers=headers)

# 3. 파싱
soup = BeautifulSoup(response.text, "html.parser")

# 4. 목표 타겟 설정
# 네이버 뉴스 랭킹 상자(rankingnews_box)들을 모두 찾는다.
news_boxes = soup.find_all("div", class_="rankingnews_box")

print(f"분석 중인 언론사 섹션 수: {len(news_boxes)}개")
print("-" * 60)

# SQL 파일 열기 및 초기 세팅
# 'naver_news.sql' 파일을 생성합니다. 
with open("naver_news.sql", "w", encoding="utf-8") as file:
    
    # 1-1 데이터베이스가 없으면 생성하고, 사용할 데이터베이스를 지정하는 쿼리를 맨 위에 작성한다.
    file.write("CREATE DATABASE IF NOT EXISTS my_scraping_db;\n")
    file.write("USE my_scraping_db;\n\n")
    
    # 1-2 뉴스를 담을 테이블 생성 구문을 작성한다.
    file.write("CREATE TABLE IF NOT EXISTS naver_news (\n")
    file.write("    id INT AUTO_INCREMENT PRIMARY KEY,\n")
    file.write("    office_name VARCHAR(50) NOT NULL,\n")
    file.write("    ranking INT NOT NULL,\n")
    file.write("    title TEXT NOT NULL\n")
    file.write(");\n\n")

    count = 0

    # 언론사별 상자를 하나씩 돕니다.
    for box in news_boxes:
        # 언론사 이름 추출
        office_name = box.find("strong", class_="rankingnews_name").text.strip()
        
        # 해당 언론사의 인기 뉴스 리스트 추출
        news_list = box.find_all("li")
        
        for news in news_list:
            try:
                # 순위 추출 (1, 2, 3...)
                rank_text = news.find("em", class_="list_ranking_num").text.strip()
                
                # 실무형 가공: '1위', '2위' 문자열에서 '위'를 떼고 순수한 숫자만 남깁니다.
                rank = int(re.sub(r"[^\d]", "", rank_text))
                
                # 뉴스 제목 추출
                title = news.find("a", class_="list_title").text.strip()
                
                # 제목에 작은따옴표(')가 있으면 SQL 문법 오류가 나므로 변환하자
                safe_title = title.replace("'", "''")
                
                count += 1
                
                print(f"[{count:02d}] [{office_name}] ({rank}) {title}")
                
                # 파일에 저장할 INSERT 쿼리문 생성
                sql_line = f"INSERT INTO naver_news (office_name, ranking, title) VALUES ('{office_name}', {rank}, '{safe_title}');\n"
                
                # SQL 파일에 한 줄씩 쓰기
                file.write(sql_line)
                    
            except AttributeError:
                # 순위나 제목이 없는 광고/빈 칸 항목은 패스
                continue

print("-" * 60)
print("=== 네이버 뉴스 랭킹 스크래핑 및 SQL 파일 생성 완료 ===")