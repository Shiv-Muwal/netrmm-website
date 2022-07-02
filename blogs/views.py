from http.client import HTTPResponse
from django.shortcuts import render
from .models import Article, Tag
# Pagination
from django.core.paginator import Paginator


# Create your views here.

def blog(request):
    if 'tag' in request.GET:
        try:
            tag = Tag.objects.get(slug=request.GET.get('tag'))
            articles = Article.objects.filter(published=True, tags__slug__in=[tag.slug]).order_by('-created_at')
        except:
            tag = None
            articles = Article.objects.filter(published=True).order_by('-created_at')
    else:
        tag = None
        articles = Article.objects.filter(published=True).order_by('-created_at')
    tags = Tag.objects.all()
    paginator = Paginator(articles, 3)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    context = {
        'articles': articles,
        'tag': tag,
        'tags': tags
    }
    return render(request, 'blogs/blog.html', context)

def article(request, slug):
    try:
        article = Article.objects.get(slug=slug, published=True)
    except:
        article = None
    tags = Tag.objects.all()
    context = {
        'article': article,
        'tags': tags
    }
    return render(request, 'blogs/article.html', context)
