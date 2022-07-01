from http.client import HTTPResponse
from django.shortcuts import render
from .models import Article
# Pagination
from django.core.paginator import Paginator


# Create your views here.

def blog(request):
    articles = Article.objects.filter(published=True).order_by('-created_at')
    paginator = Paginator(articles, 3)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    context = {
        'articles': articles
    }
    return render(request, 'blogs/blog.html', context)

def article(request, slug):
    article = Article.objects.get(slug=slug)
    context = {
        'article': article
    }
    return render(request, 'blogs/article.html', context)
