from django.shortcuts import render
from .models import Exhibit

def index(request):
    return render(request, 'museum/index.html')

def about(request):
    return render(request, 'museum/about.html')

def exhibits(request):
    exhibits = Exhibit.objects.all()
    return render(request, 'museum/exhibits.html', {'exhibits': exhibits})
