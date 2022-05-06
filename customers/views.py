from django.shortcuts import render, reverse, redirect
from .models import Customer
from .forms import CustomerForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def add_customer(request):
    """
    Add a customer.
    """
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save(commit=False)
            customer.save()
            return redirect('homepage')
        else:
            form = CustomerForm(request.POST)
            context = {
                'form': form,
                'anchor': 'contact'
                }
            return render(request, 'homepage/index.html', context)

