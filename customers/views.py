from django.shortcuts import render, reverse, redirect
from .models import Customer,ContactUs
from .forms import CustomerForm,contactForm
from django.contrib.auth.decorators import login_required

from django.contrib import messages

from django.http import HttpResponse
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes, force_text
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.template.loader import render_to_string
from .tokens import account_activation_token
from django.core.mail import EmailMessage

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
            current_site = get_current_site(request)
            mail_subject = 'Activate your NetRMM Trial Account.'
            message = render_to_string('email_verify/acc_active_email.html', {
                'user': customer,
                'domain': current_site.domain,
                'uid':urlsafe_base64_encode(force_bytes(customer.pk)),
                'token':account_activation_token.make_token(customer),
            })
            to_email = form.cleaned_data.get('email')
            email = EmailMessage(
                        mail_subject, message, to=[to_email]
            )
            email.content_subtype = "html" # this is the crucial part 
            email.send()
            return render(request,'email_verify/email_sent.html')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request,form.fields[field].label + " : " + error)
            return redirect('customers:add_customer')    
    context = {
                'form': form,
                }
    return render(request, 'contact/get-started.html', context)

def activate(request, uidb64, token):
    try:
        uid = force_text(urlsafe_base64_decode(uidb64))
        user = Customer.objects.get(pk=uid)
    except(TypeError, ValueError, OverflowError, Customer.DoesNotExist):
        user = None
    if user is not None and account_activation_token.check_token(user, token):
        user.email_verified = True
        user.save()
        
        # return redirect('home')
        return render(request,'email_verify/email_activate.html')
    else:
        return HttpResponse('Activation link is invalid!')

def contact_us(request):
    form = contactForm()
    if request.method == 'POST':
        form = contactForm(request.POST)
        if form.is_valid():
            customer = form.save(commit=False)
            customer.save()
            messages.success(request,"Contact Request Recieved.")
            return redirect('customers:contact_us')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request,form.fields[field].label + " : " + error)
            return redirect('customers:contact_us')
            
    context = {
                'form': form,
                }
    return render(request,'contact/contact-us.html',context)