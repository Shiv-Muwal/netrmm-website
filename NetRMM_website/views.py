from django.shortcuts import render
from customers.forms import CustomerForm
# Create your views here.

def homepage(request):
    form = CustomerForm()
    context = {
        'form': form
        }
    return render(request, 'homepage/index.html', context)