from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from .forms import LoginForm, RegistrationForm
from django.core.paginator import Paginator
from apps.main.models import Like, Dislike


def login_user(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(
                username=username,
                password=password
            )
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = LoginForm()

    context = {
        'form': form
    }
    return render(request, "users/login.html", context)


def register_user(request):
    if request.method == 'POST':
        print(request.POST)
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login-user')
    else:
        form = RegistrationForm()

    context = {
        'form': form
    }
    return render(request, "users/registration.html", context)


def logout_user(request):
    logout(request)
    return redirect('home')


def show_profile_page(request, username):
    author = User.objects.get(username=username)
    articles = author.articles.all()

    for article in articles:
        try:
            article.likes
        except Exception as e:
            Like.objects.create(article=article)

        try:
            article.dislikes
        except Exception as e:
            Dislike.objects.create(article=article)

    total_views = sum([article.views for article in articles])
    total_comments = sum([article.comments.all().count() for article in articles])
    total_likes = sum([article.likes.user.all().count() for article in articles])
    total_dislikes = sum([article.dislikes.user.all().count() for article in articles])

    paginator = Paginator(articles, 8)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    context = {
        'author': author,
        'articles': articles,
        'total_views': total_views,
        'total_comments': total_comments,
        'total_dislikes': total_dislikes,
        'total_likes': total_likes


    }
    return render(request, 'users/profile.html', context)
