# customers/sitemaps.py
from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.6
    changefreq = 'monthly'

    def items(self):
        return ['customers:contact_us', 'customers:add_customer']

    def location(self, item):
        return reverse(item)

