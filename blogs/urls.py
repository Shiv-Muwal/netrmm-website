from django.urls import path, include
from . import views
from .feeds import LatestArticlesFeed

app_name = 'blogs'

urlpatterns= [

    # Blogs
    path('', views.blog, name='blog'),

    # Individual Article
    path('<slug>', views.article, name='article'),

    # RSS Feed
    path('rss/', LatestArticlesFeed(), name='article_feed'),
]
