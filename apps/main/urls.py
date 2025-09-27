from django.urls import path

from . import views


urlpatterns = [
    path('', views.show_home_page, name='home'),
    path('contact/', views.show_contacts_page, name='contacts'),
    path('faqs/', views.show_faqs_page, name='faqs'),
    path('categories/<int:category_id>',  views.show_category_page, name='category-page'),
    path('articles/<int:article_id>/', views.get_article_page, name='article-page'),
    path('articles/<int:article_id>/delete/', views.ArticleDeleteView.as_view(), name='article-delete'),
    path('articles/<int:article_id>/update/', views.ArticleUpdateView.as_view(), name='article-update'),
    path('articles/<int:article_id>/<str:action>/', views.add_like_or_dislike, name='vote'),
    path('create/', views.create_article_page, name='create-article'),
    path('search/', views.search_articles, name='search')
]


