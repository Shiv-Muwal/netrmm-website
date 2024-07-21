# sitemaps.py
from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse
from .models import Document, Category

class DocumentSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Document.objects.filter(published=True).order_by('id')  

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return reverse('docs:document_view', args=[obj.category.slug if obj.category else '-', obj.slug])

class DocCategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Category.objects.all().order_by('name')

    def location(self, obj):
        return reverse('docs:all_docs')