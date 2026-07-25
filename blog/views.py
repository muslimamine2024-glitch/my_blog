from django.shortcuts import render, get_object_or_404,redirect, get_list_or_404
from .models import Post,User
from .forms import PostForm
from django.contrib.auth.decorators import login_required
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework import viewsets
from .serializers import PostSerializer
from .permissions import IsAuthorOrReadOnly
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from .pagination import PaginationPost
    
class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.select_related('author').all()
    
    serializer_class = PostSerializer
    
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    
    pagination_class = PaginationPost
    
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    
    fielterset_fields = ['author']
    
    search_fields = ['title', 'author', 'content']
    
    ordering_fields = ['date', 'title']
    
    ordering = ['-date']
    
    
    def perform_create(self, serializer):
        serializer.save(author = self.request.user)
        




























def home(request):
    posts_queryset=Post.objects.select_related('author').all().order_by('-date')
    context={
        'posts':posts_queryset,
        'page_title':'اخر تدوينات اليوم'
    }
    return render(request,'blog/home.html',context)

def detail_post(request,pk):
    post=get_object_or_404(Post,pk=pk)
    context={
        'post':post
    }
    return render(request,'blog/post.html',context)


@login_required
def create_post(request):
    if request.method == 'POST':
        form=PostForm(request.POST,request.FILES)
        if form.is_valid():
            post_instance=form.save(commit=False)
            post_instance.author=request.user
            post_instance.save()
            return redirect('blog:blog-home')
    else:
        form= PostForm()
    context={
        "form":form
    }
    return render(request,'blog/post_new.html',context)

def account_page(request,pk):
    account=get_object_or_404(User,pk=pk)
    queyset_posts=get_list_or_404(Post,author=account)
    context={
        'user':account,
        'posts':queyset_posts
        }
    return render(request,'blog/account.html',context)
    