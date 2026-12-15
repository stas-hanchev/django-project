from django.shortcuts import render
from .models import News

def news_home(request):
    news = News.objects.order_by('-date')
    return render(request, 'news/index.html', {'title': 'Новини', 'news': news})