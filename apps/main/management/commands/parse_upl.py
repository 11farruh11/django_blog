from django.core.management.base import BaseCommand
from utils.upl_parser import get_categories, get_articles
import json
from apps.main.models import Category, Article
from django.contrib.auth.models import User


class Command(BaseCommand):
    def handle(self, *args, **options):
        # categories = get_categories()
        # articles = get_articles(categories)
        # with open("articles.json", "w", encoding="utf-8") as f:
        #     json.dump(articles, f, ensure_ascii=False, indent=4)

        with open('articles.json', mode='r', encoding='utf-8')as file:
            articles = json.load(file)

        admin = User.objects.get(username='admin')

        for category_name, category_articles in articles.items():
            new_category, created = Category.objects.get_or_create(name=category_name)
            print(new_category)
            for _article in category_articles:
                new_article = Article.objects.create(
                    title=_article.get('title'),
                    short_description=_article.get('text'),
                    full_description=_article.get('body'),
                    category=new_category,
                    author=admin
                )
                print(new_article)