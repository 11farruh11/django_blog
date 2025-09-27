from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['id']


class FAQ(models.Model):
    question = models.CharField(max_length=100, verbose_name='Вопрос')
    answer = models.TextField(verbose_name='Ответ')

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = 'Вопрос-ответ'
        verbose_name_plural = 'Вопросы-ответы'


class Article(models.Model):
    title = models.CharField(max_length=255, verbose_name='Название')
    short_description = models.TextField(verbose_name='Краткое описание', null=True, blank=True)
    full_description = models.TextField(verbose_name='Полное описание')
    preview = models.ImageField(upload_to='articles/reviews/', verbose_name='Заставка', null=True, blank=True)
    views = models.IntegerField(default=0, verbose_name='Кол-во просмотров')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категрии', related_name='articles')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор', related_name='articles')
    is_visible = models.BooleanField(verbose_name='Показывать ли на сайте?', default=True)
    created_at = models.DateTimeField(verbose_name='Время создания', auto_now_add=True)
    updated_at = models.DateTimeField(verbose_name='Время обновления', auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article-page', kwargs={'article_id': self.pk})

    def get_preview(self):
        if not self.preview:
            return 'https://i.pinimg.com/736x/90/cd/f1/90cdf1ed6438f70e0a7b7a6212fe8c29.jpg'
        return self.preview.url



    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'


class Comment(models.Model):
    text = models.TextField(verbose_name='Комментарий')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name='Автор')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments', verbose_name='Статья', null=True)
    created_at = models.DateTimeField(verbose_name='Дата добавления', auto_now_add=True)

    def __str__(self):
        return self.author.username

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'


def make_article_gallery_path(instance, filename):
    return f'articles/gallery/{instance.article.pk}/{filename}'


class ArticleImage(models.Model):
    image = models.ImageField(upload_to=make_article_gallery_path, verbose_name='Фото')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='images')

    def __str__(self):
        return self.article.title

    class Meta:
        verbose_name = 'Фото статьи'
        verbose_name_plural = 'Фото статьи'


class Like(models.Model):
    article = models.OneToOneField(Article, on_delete=models.CASCADE, related_name='likes')
    user = models.ManyToManyField(User, related_name='likes')


class Dislike(models.Model):
    article = models.OneToOneField(Article, on_delete=models.CASCADE, related_name='dislikes')
    user = models.ManyToManyField(User, related_name='dislikes')


class ArticleViewsCount(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='article_views')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='article_views')