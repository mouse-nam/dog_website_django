from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

from core.models import Breed


def home(request):
    return render(request, "core/home.html", context={})

def about(request):
    return render(request, "core/about.html", context={})

def breeds(request):
    kutta = "Mera kutta "
    breeds = Breed.objects.all()

    context = {
        "breeds": breeds,
        "key": kutta,
    }
    return render(request, "core/breeds.html", context=context)
