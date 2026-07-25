from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display=('title','author','date','pic')
    search_fields=('title','author','content')
    list_filter=('date',)
    ordering=('-date',)