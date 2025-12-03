from django.urls import path
from .views import BlogPostListCreate
from .views import BlogPostRetrieveUpdateDestroy

urlpatterns = [
    path("blogposts/", BlogPostListCreate.as_view(), name="blogpost-list-create"),
    path("blogposts/<int:pk>/", BlogPostRetrieveUpdateDestroy.as_view(), name="blogpost-detail"),
]