from django.forms import ModelForm
from .models import Customer

class CustomerForm(ModelForm):
    class Meta:
        model = Customer
        fields = [
            'firstname',
            'lastname',
            'company_name',
            'bracket',
            'email',
            'phone_number',
            'address',
            'country',
            'subdomain',
            'number_of_devices',
            'contact_mode',
        ]
