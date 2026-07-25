from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model=Post
        fields=['title','content','pic']
        labels={
            'title':'عنوان المقال',
            'content':'محتوى المقال',
            'pic':'صورة المقال'
        }