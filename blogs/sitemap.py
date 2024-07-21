# blogs/sitemaps.py

from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse
from .models import Article

class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'daily'

    def items(self):
        return ['blogs:blog', 'blogs:article_feed']

    def location(self, item):
        return reverse(item)

class ArticleSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.6

    def items(self):
        return Article.objects.filter(published=True).order_by('-created_at')

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return obj.url()
