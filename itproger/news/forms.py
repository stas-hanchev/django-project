from django import forms
from .models import News


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'announcement', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'announcement': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }
