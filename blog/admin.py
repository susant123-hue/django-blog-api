from django.contrib import admin
from .models import BlogPost, Author, Category, Tag
# Register your models here.
admin.site.register(BlogPost)
admin.site.register(Author)
admin.site.register(Category)
admin.site.register(Tag)