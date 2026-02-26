import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/articles/'

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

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

    preview_text = article.get_text(separator=' ').lower()

    for keyword in KEYWORDS:
        if keyword.lower() in preview_text:
            print(f'{date} – {title} – {link}')
            break
