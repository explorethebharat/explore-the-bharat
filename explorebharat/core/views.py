
from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')


def arunachal(request):
    return render(request, 'core/arunachal.html')

def himachal(request):
    return render(request, 'core/himachal.html')

