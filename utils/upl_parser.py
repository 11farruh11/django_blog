import json

import requests
import bs4

from pathlib import Path

root_dir = Path().resolve()


url = 'https://upl.uz'


def get_soup(site_url: str):
    html = requests.get(site_url)
    html.raise_for_status()
    return bs4.BeautifulSoup(html.text, 'html.parser')


def get_categories():
    soup = get_soup(url)

    nav_row = soup.find('div', class_='nav_row')

    categories = nav_row.find_all('li')
    result = []
    for category in categories:
        tag_a = category.find('a')

        result.append({
            'name': tag_a.get_text(strip=True),
            'href': url + tag_a.get('href')
        })
    return result

# полученный список словарей сохранитбь в json файл


# categories = get_categories()
# with open('categories.json', mode='w', encoding='utf-8') as file:
#     json.dump(categories, file, indent=4, ensure_ascii=False)

def get_articles(categories):

    result = {}
    for category in categories:
        category_name = category.get('name')



        soup = get_soup(category.get('href'))

        content_block = soup.find('div', id='content-block')

        result[category_name] = []

        for item in content_block.find_all('div', class_='sh-news'):
            title = item.find('h2').get_text(strip=True)
            text = item.find('div', class_='sh-text').next.get_text(strip=True)
            img = item.find('img').get('data-src')
            link = item.find('a')['href']

            inner_soup = get_soup(link)
            body = inner_soup.find('div', {'itemprop': 'articleBody'}).get_text(strip=True)

            result[category_name].append({
                'title': title,
                'text': text,
                'img': img,
                'body': body
            })

    return result


# articles = get_articles()
#
# with open('articles.json', mode='w', encoding='utf-8') as file:
#     json.dump(articles, file, indent=4, ensure_ascii=False)
