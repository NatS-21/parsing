import requests
from bs4 import BeautifulSoup
import time

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/articles/'

HEADERS = {
    'User-Agent': 'Mozilla/5.0'
}


def article_contains_keywords(link):
    response = requests.get(link, headers=HEADERS)
    soup = BeautifulSoup(response.text, 'lxml')

    body = soup.find('div', class_='tm-article-body')

    if not body:
        return False

    text = body.get_text(separator=' ').lower()

    return any(keyword.lower() in text for keyword in KEYWORDS)


response = requests.get(URL, headers=HEADERS)
soup = BeautifulSoup(response.text, 'lxml')

articles = soup.find_all('article')

for article in articles:

    title_tag = article.find('a', class_='tm-title__link')
    if not title_tag:
        continue

    title = title_tag.text.strip()

    link = 'https://habr.com' + title_tag['href']

    time_tag = article.find('time')
    date = time_tag.text.strip() if time_tag else 'Нет даты'

    preview = article.get_text(separator=' ').lower()

    preview_match = any(keyword.lower() in preview for keyword in KEYWORDS)

    full_match = False

    if not preview_match:
        full_match = article_contains_keywords(link)
        time.sleep(0.5)

    if preview_match or full_match:
        print(f'{date} – {title} – {link}')
