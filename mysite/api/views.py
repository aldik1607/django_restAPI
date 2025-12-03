from django.shortcuts import render
from rest_framework import generics
from .models import BlogPost
from .serializers import BlogPosstSerializer
from rest_framework.response import Response
from rest_framework import status

class BlogPostListCreate(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPosstSerializer

    def delete(self, request, *args, **kwargs):
        BlogPost.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class BlogPostRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPosstSerializer
    lookup_field = 'pk'
