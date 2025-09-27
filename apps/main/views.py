from django.shortcuts import render, redirect
from .models import Category, Article, Like, Dislike, ArticleViewsCount
from django.core.paginator import Paginator
from .forms import ArticleForm, CommentForm
from django.contrib.auth.decorators import login_required
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse
from django.http import HttpResponse


class ArticleDeleteView(DeleteView):
    model = Article
    template_name = 'main/article_confirm_delete.html'
    success_url = '/'
    pk_url_kwarg = 'article_id'


class ArticleUpdateView(UpdateView):
    model = Article
    template_name = 'main/article_form.html'
    form_class = ArticleForm
    pk_url_kwarg = 'article_id'

    def get_context_data(self):
        context = super().get_context_data()
        title = 'Создать' if 'create' in self.request.path else 'Обновить'
        context['title'] = title
        return context


def show_home_page(request):
    articles = Article.objects.all().order_by('-created_at')

    paginator = Paginator(articles, 8)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    context = {
        'articles': articles
    }
    return render(request, "main/index.html", context)


def show_contacts_page(request):
    return render(request, "main/contacts.html")


def show_about_page(request):
    return render(request, "main/about.html")


def show_faqs_page(request):
    return render(request, "main/faqs.html")


def show_category_page(request, category_id):

    sort_query = request.GET.get('sort')
    page = request.GET.get('page')

    query_params = ''
    page_query = ''

    if sort_query is not None:
        query_params += f'&sort={sort_query}'

    if page:
        page_query += f'&page={page}'

    sorting_data = {
        'По алфавиту': ['title', '-title'],
        'По просмотрам': ['views', '-views'],
        'По Дате': ['created_at', '-created_at']
    }

    category = Category.objects.get(pk=category_id)

    if sort_query:
        articles = Article.objects.filter(category=category).order_by(sort_query)
    else:
        articles = Article.objects.filter(category=category)

    paginator = Paginator(articles, 6)

    articles = paginator.get_page(page)

    context = {
        'category': category,
        'articles': articles,
        'sorting_data': sorting_data,
        'query_params': query_params,
        'page_query':  page_query
    }
    return render(request, "main/category_page.html", context)


@login_required(login_url='login-user')
def get_article_page(request, article_id):
    article = Article.objects.get(pk=article_id)

    try:
        article.likes
    except Exception as e:
        Like.objects.create(article=article)

    try:
        article.dislikes
    except Exception as e:
        Dislike.objects.create(article=article)

    if request.method == 'POST':
        form = CommentForm(data=request.POST)
        if form.is_valid():
            form = form.save(commit=False)
            form.article = article
            form.author = request.user
            form.save()
            return redirect('article-page', article.pk)
    else:
        form = CommentForm()

    if request.user.is_authenticated:
        viewed_article, created = ArticleViewsCount.objects.get_or_create(
            article=article,
            user=request.user
        )

        if created:
            article.views += 1
            article.save()

    context = {
        'article': article,
        'form': form
    }
    return render(request, 'main/article_page.html', context)


def create_article_page(request):
    title = 'Создать' if 'create' in request.path else 'Обновить'

    if request.method == 'POST':
        form = ArticleForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form = form.save(commit=False)
            form.author = request.user
            form.save()
            return redirect('article-page', form.pk)
    else:
        form = ArticleForm()
    context = {
        'title': title,
        'form': form
    }
    return render(request, 'main/article_form.html', context)


def add_like_or_dislike(request, article_id, action):
    article = Article.objects.get(pk=article_id)

    if action == 'add_like':
        if request.user in article.likes.user.all():
            article.likes.user.remove(request.user.pk)
        else:
            article.likes.user.add(request.user.pk)
            article.dislikes.user.remove(request.user.pk)
    elif action == 'add_dislike':
        if request.user in article.dislikes.user.all():
            article.dislikes.user.remove(request.user.pk)
        else:
            article.dislikes.user.add(request.user.pk)
            article.likes.user.remove(request.user.pk)

    return redirect('article-page', article.pk)


def search_articles(request):
    query_params = ''

    query = request.GET.get('q')
    articles = Article.objects.filter(title__iregex=query)

    if query is not None:
        query_params += f'&q={query}'

    paginator = Paginator(articles, 5)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    context = {
        'articles': articles,
        'query': query,
        'query_params': query_params
    }
    return render(request, 'main/search_page.html', context)
