from django.shortcuts import render
from customers.forms import CustomerForm
# Create your views here.

def homepage(request):
    return render(request, 'homepage/index.html')

def about(request):
    return render(request,"about/about.html")