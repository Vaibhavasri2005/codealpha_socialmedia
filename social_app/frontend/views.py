from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate, login
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
import json
from .models import Post
User = get_user_model()


@login_required
def profile_page(request):
    print("🔐 User in session:", request.user)
    return render(request, 'frontend/profile.html', {'user': request.user})


# ✅ Home page (basic text)
def home(request):
    return HttpResponse("Welcome to the Frontend!")


def login_page(request):
    print("Is user authenticated?", request.user.is_authenticated)
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('profile_page')
        else:
            return render(request, 'frontend/login.html', {
                'error': 'Invalid username or password',
                'entered_username': username
            })

    return render(request, 'frontend/login.html')


# ✅ Render register page
def register(request):
    return render(request, 'frontend/register.html')


# ✅ API: Register user (still using JSON+fetch)
from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def api_register(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            email = data.get('email')
            password = data.get('password')

            if not username or not password:
                return JsonResponse({'error': 'Username and password are required'}, status=400)

            if User.objects.filter(username=username).exists():
                return JsonResponse({'error': 'Username already taken'}, status=400)

            User.objects.create_user(username=username, email=email, password=password)
            return JsonResponse({'message': 'User registered successfully'})

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

    return JsonResponse({'error': 'Invalid request method'}, status=405)


# ✅ API: Create a post
@csrf_exempt
@login_required
def create_post(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            content = data.get('content')

            if not content:
                return JsonResponse({'error': 'Post content is required'}, status=400)

            Post.objects.create(user=request.user, content=content)
            return JsonResponse({'message': 'Post created successfully'})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return JsonResponse({'error': 'Invalid request method'}, status=405)


# ✅ API: Get posts by username
@login_required
def get_posts(request):
    username = request.user.username 
    if not username:
        return JsonResponse({'error': 'Username required'}, status=400)

    posts = Post.objects.filter(user__username=username).order_by('-created_at')
    post_list = [
        {
            'content': post.content,
            'created_at': post.created_at.strftime("%Y-%m-%d %H:%M")
        }
        for post in posts
    ]

    return JsonResponse({'posts': post_list})
