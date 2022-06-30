from http.client import HTTPResponse
from django.shortcuts import render
from .models import Article

# Create your views here.

def blog(request):
    articles = Article.objects.filter(published=True)
    context = {
        'articles': articles
    }
    return render(request, 'blogs/blog.html', context)
    # return HTTPResponse(articles)

def article(request, slug):
    pass
