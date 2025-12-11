from django.shortcuts import render, redirect
from .models import ContactInfo
from .forms import ContactForm
from django.urls import reverse

def contact_list(request):
    contacts = ContactInfo.objects.order_by('-created_at')
    return render(request, 'contact_list.html', {'contacts': contacts})

def contact_create(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect(reverse('contact_list'))
    else:
        form = ContactForm()
    return render(request, 'contact_form.html', {'form': form})
