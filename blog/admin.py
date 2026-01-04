from django.contrib import admin
from .models import BlogPost, BlogCommentModel

# Register your models here.
@admin.register(BlogPost)
class BlogAdmin(admin.ModelAdmin):
	list_display = ('user', 'title', 'created_at', 'updated_at')

@admin.register(BlogCommentModel)
class BlogAdmin(admin.ModelAdmin):
	list_display = ('user', 'comments', 'com_created_at')