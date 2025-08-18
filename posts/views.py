from django.shortcuts import render, get_object_or_404
from .models import Post, Comment, Like

# --- HTML view (already working) ---
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/post_list.html', {'posts': posts})


# --- API views (DRF) ---
from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Post
from .serializers import PostSerializer, CommentSerializer, LikeSerializer
from django.urls import path
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # or redirect to posts
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
class PostListCreateView(generics.ListCreateAPIView):
    """
    GET /api/posts/      -> list posts
    POST /api/posts/     -> create a post (auth required)
    """
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # the logged-in user becomes the post author
        serializer.save(user=self.request.user)


class CommentListCreateView(generics.ListCreateAPIView):
    """
    GET /api/posts/<pk>/comments/  -> list comments for that post
    POST /api/posts/<pk>/comments/ -> add a comment (auth required)
    """
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Comment.objects.filter(post_id=self.kwargs['pk']).order_by('created_at')

    def perform_create(self, serializer):
        post = get_object_or_404(Post, pk=self.kwargs['pk'])
        serializer.save(user=self.request.user, post=post)


class LikeToggleView(APIView):
    """
    POST /api/posts/<pk>/like/ -> toggle like/unlike for logged-in user.
    Returns: {liked: bool, like_count: int}
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        like, created = Like.objects.get_or_create(post=post, user=request.user)
        if not created:
            # already liked -> unlike
            like.delete()
            liked = False
        else:
            liked = True
        return Response({
            "liked": liked,
            "like_count": post.likes.count(),
        }, status=status.HTTP_200_OK)
urlpatterns = [
    path('api/posts/', PostListCreateView.as_view(), name='api-posts'),
]

