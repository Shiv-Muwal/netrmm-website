from django.urls import path, include
from . import views

app_name = 'blogs'

urlpatterns= [

    # Blogs
    path('', views.blog, name='blog'),

    # Individual Article
    path('<slug>', views.article, name='article'),

]
