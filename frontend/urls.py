from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_page, name='login'),  # this is the correct view
    path('register/', views.register, name='register'),
    path('profile/', views.profile_page, name='profile_page'),  # keep one consistent name
    path('api/create-post/', views.create_post, name='create_post'),
    path('api/get-posts/', views.get_posts, name='get_posts'),
]
