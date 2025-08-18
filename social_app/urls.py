from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views



# Homepage
def home(request):
    return HttpResponse("<h1>Welcome to Social Media App</h1><p><a href='/profile/'>Go to Profile</a></p>")

urlpatterns = [
    path('', home, name='home'),  # Homepage

    path('admin/', admin.site.urls),

    # Authentication (login/logout using Django views)
    path('login/', auth_views.LoginView.as_view(template_name='frontend/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # Your custom app routes
    path('', include('frontend.urls')),              # register/, profile/, api/ routes
    path('posts/', include('posts.urls')),           # HTML views for posts
    path('api/posts/', include('posts.api_urls')),   # API: create, like, list posts
]

# Serve media and static files during development
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.STATICFILES_DIRS:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
