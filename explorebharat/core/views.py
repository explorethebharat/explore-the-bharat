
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
    return redirect("https://explorethebharat.github.io/explore-the-bharat/uttarakhand/")


def meghalaya(request):
    return redirect("https://explorethebharat.github.io/explore-the-bharat/meghalaya/")


def rajasthan(request):
    return redirect("https://explorethebharat.github.io/explore-the-bharat/rajasthan/")


def andaman(request):
    return redirect("https://explorethebharat.github.io/explore-the-bharat/andaman-and-nicobar/")
