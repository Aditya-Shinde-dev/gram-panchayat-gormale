
from django.shortcuts import render
from .models import Notice, Scheme

def home_page(request):
    notices = Notice.objects.all().order_by('-date')
    schemes = Scheme.objects.all()

    return render(request, 'home.html', {
        'notices': notices,
        'schemes': schemes
    })
