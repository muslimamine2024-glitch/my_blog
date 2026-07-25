from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
app_name='blog'

router = DefaultRouter()

router.register(r'posts',views.PostViewSet,basename='post')

urlpatterns=[
    path('',views.home,name="blog-home"),
    path('post/<int:pk>/',views.detail_post,name='post-detail'),
    path('post/new/',views.create_post,name='post-new'),
    path('account/<int:pk>/',views.account_page,name='account-page'),
    path('api/',include(router.urls)),
    path('api/api-token-auth/',obtain_auth_token,name='api-token-auth')
]