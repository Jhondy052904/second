from django.shortcuts import render

def home(request):
    return render(request, 'secondApp/home.html')

