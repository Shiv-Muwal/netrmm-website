from django.shortcuts import render
from customers.forms import CustomerForm
# Create your views here.
from blogs.models import Article, Tag
# Pagination
from django.core.paginator import Paginator


def homepage(request):
    return render(request, 'homepage/index.html')

def buildwithnetrmm(request):
    return render(request, 'buildwithnetrmm/buildwithus.html')

def pricing(request):
    return render(request, 'pricing/pricing.html')



def releasenotes(request):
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
    return render(request, 'release_notes/release_notes.html', context)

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