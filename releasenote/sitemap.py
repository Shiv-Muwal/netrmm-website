# releasenote/sitemaps.py
from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse
from .models import ReleaseNote

class ReleaseNoteListSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        return ['releasenote:releasenotes']

    def location(self, item):
        return reverse(item)


class ReleaseNoteDetailSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return ReleaseNote.objects.all()

    def lastmod(self, obj):
        return obj.year.year

    def location(self, obj):
        return reverse('releasenote:releasenote_detailed', args=[str(obj.unique_id)])
