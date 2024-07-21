# sitemaps.py
from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse

class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 1.0

    def items(self):
        return [
            'homepage',
            'login',
            'featurerequest',
            'pricing',
            'buildwithnetrmm',
            'features',
            'faq',
            'security',
            'terms_of_service',
            'privacy_policy',
            'careers',
            'about',
        ]

    def location(self, item):
        return reverse(item)
