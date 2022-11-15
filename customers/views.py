from django.shortcuts import render, reverse, redirect
from .models import Customer
from .forms import CustomerForm
from django.contrib.auth.decorators import login_required
from verify_email.email_handler import send_verification_email

# Create your views here.
def add_customer(request):
    """
    Add a customer.
    """
    form = CustomerForm()
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save(commit=False)
            customer.save()

            return redirect('homepage')
    context = {
                'form': form,
                }
    return render(request, 'contact/contact_us.html', context)

