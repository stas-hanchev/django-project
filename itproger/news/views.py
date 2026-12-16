from django.shortcuts import redirect, render
from .forms import NewsForm
from .models import News
from django.views.generic import DetailView

def news_home(request):
    news = News.objects.order_by('-date')
    return render(request, 'news/index.html', {'title': 'Новини', 'news': news})

class NewsDetailView(DetailView):
    model = News
    template_name = 'news/detail.html'
    context_object_name = 'news'
    pk_url_kwarg = 'pk'

def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('news_home')
        else:
            error = 'Форма була не валідною'
            return render(request, 'news/create.html', {'title': 'Створити новину', 'form': form, 'error': error})
    else:
        form = NewsForm()
    return render(request, 'news/create.html', {'title': 'Створити новину', 'form': form})