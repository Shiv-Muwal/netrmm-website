from django.urls import path, include
from . import views

app_name = "customers"

urlpatterns = [
    # path('', views.customers, name='customers'),
    path('contact-us/', views.add_customer, name='add_customer'),
    # path('<slug>/edit', views.edit_customer, name='edit_customer'),
]
