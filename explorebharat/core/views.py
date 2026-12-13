
from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')


def arunachal(request):
    return render(request, 'core/arunachal.html')

def himachal(request):
    return render(request, 'core/himachal.html')

# New destination guides are hosted on GitHub Pages.
# Redirect Django URLs to the published static guide pages.
from django.shortcuts import redirect


def uttarakhand(request):
    return render(request, 'core/uttrakhand.html')

def meghalaya(request):
    return render(request, 'core/meghalaya.html')


def rajasthan(request):
    return render(request, 'core/rajasthan.html')

def andaman(request):
    return render(request, 'core/andaman.html')
