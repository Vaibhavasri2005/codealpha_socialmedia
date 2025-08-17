from django.urls import path
from .views import (
    PostListCreateView,
    CommentListCreateView,
    LikeToggleView,
)

urlpatterns = [
    path('', PostListCreateView.as_view(), name='api-posts'),
    path('<int:pk>/comments/', CommentListCreateView.as_view(), name='api-post-comments'),
    path('<int:pk>/like/', LikeToggleView.as_view(), name='api-post-like'),
]
