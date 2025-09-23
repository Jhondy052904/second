from django.shortcuts import render
from .models import Post

def home(request):
    posts = Post.objects.all()
    return render(request, 'secondApp/home.html', {'posts': posts})

def about(request):
    return render(request, 'secondApp/about.html')
