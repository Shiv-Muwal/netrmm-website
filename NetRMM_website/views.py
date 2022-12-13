from django.shortcuts import render
from customers.forms import CustomerForm
# Create your views here.

def homepage(request):
    return render(request, 'homepage/index.html')

def features(request):
    return render(request, 'features/features.html')

def about(request):
    return render(request,"about/about.html")

def privacy_policy(request):
    return render(request,"legal_pages/privacy_policy.html")

def terms_of_service(request):
    return render(request,"legal_pages/terms_of_service.html")