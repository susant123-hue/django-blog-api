from rest_framework import viewsets
from .models import BlogPost
from .serializers import BlogPostSerializer


class BlogViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
