from django.shortcuts import render
from customers.forms import CustomerForm
# Create your views here.
from blogs.models import Article, Tag
# Pagination
from django.core.paginator import Paginator


def homepage(request):
    articles = Article.objects.all().order_by('-created_at')[:3]
    context = {
        'articles':articles
    }
    return render(request, 'homepage/index.html',context)

def buildwithnetrmm(request):
    return render(request, 'buildwithnetrmm/buildwithus.html')

def pricing(request):
    return render(request, 'pricing/pricing.html')

def features(request):
    return render(request, 'features/features.html')

def faqs(request):
    return render(request, 'faq/faq.html')

def about(request):
    return render(request,"about/about.html")

def featurerequest(request):
    return render(request,'featurerequest/featurerequest.html')

def privacy_policy(request):
    return render(request,"legal_pages/privacy_policy.html")

def terms_of_service(request):
    return render(request,"legal_pages/terms_of_service.html")

def security(request):
    return render(request,"legal_pages/security.html")

def careers(request):
    return render(request,"careers/careers.html")