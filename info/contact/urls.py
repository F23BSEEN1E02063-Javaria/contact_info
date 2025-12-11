from django.urls import path
from .views import contact_list, contact_create

urlpatterns = [
    path('', contact_list, name='contact_list'),
    path('add/', contact_create, name='contact_create'),
]
