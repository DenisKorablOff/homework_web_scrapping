import requests
from bs4 import BeautifulSoup
from fake_headers import Headers

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/articles/'

headers = Headers(browser='chrome', os='win').generate()

response = requests.get(URL, headers=headers)

if response.status_code == 200:
    print("Связь с Хабром установлена! Ответ получен.")

    html_code = response.text

    soup = BeautifulSoup(html_code, 'lxml')

    articles = soup.find_all('article')
    print(f"\nНайдено статей: {len(articles)}")

    found_count = 0

    for index, article in enumerate(articles, 1):

        title_tag = article.find('h2', class_='tm-title')
        title = title_tag.find('a').find('span').get_text() if title_tag else "Нет заголовка"

        link_tag = article.find('a', class_='tm-title__link')
        link = "https://habr.com" + link_tag.get('href') if link_tag else "Нет ссылки"

        time_tag = article.find('time')
        date = time_tag.get('datetime') if time_tag else "Нет даты"

        preview_div = article.find('div', class_=lambda x: x and 'article-formatted-body' in x)
        preview = preview_div.get_text() if preview_div else ""

        full_text = (title + " " + preview).lower()

        found_keywords = []
        for keyword in KEYWORDS:
            if keyword.lower() in full_text:
                found_keywords.append(keyword)

        if found_keywords:
            found_count += 1
            formatted_date = date[:10] + " " + date[11:16] if len(date) > 16 else date
            keywords_str = ", ".join(found_keywords)

            print(f"\nСтатья {found_count}")
            print(f"Дата: {formatted_date}")
            print(f"Заголовок: {title}")
            print(f"Ссылка: {link}")
            print(f"Найденные ключевые слова: {keywords_str}")
    if found_count == 0:
        print("К сожалению, не найдено статей с указанными ключевыми словами.")
    else:
        print(f"Всего найдено статей: {found_count}")
else:
    print(f"Ошибка! Сайт вернул статус: {response.status_code}")

