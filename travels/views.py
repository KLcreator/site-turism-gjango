from django.shortcuts import render

from django.shortcuts import render
def home(request):
    return render(request, 'travels/home.html')
def destinations(request):
    return render(request, 'travels/destinations.html')
def tips(request): return render(request, 'travels/tips.html')