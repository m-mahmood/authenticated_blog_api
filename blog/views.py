from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import BlogPost, BlogCommentModel
from django.contrib.auth import get_user_model
from .serializers import BlogPostSerializer, CommentSerializer, RegisterSerializer
from .paginations import CustomPagination
from rest_framework.filters import SearchFilter
from .permissions import OwnershipPermission

User = get_user_model()


# Create your views here.
class PublicBlogsView(generics.ListAPIView):
	queryset = BlogPost.objects.all()
	serializer_class = BlogPostSerializer
	pagination_class = CustomPagination
	search_fields = ['title', 'content']
	filter_backends = [SearchFilter]
	

class PublicBlogDetailView(generics.RetrieveAPIView):
	queryset = BlogPost.objects.all()
	serializer_class = BlogPostSerializer

class RegisterView(generics.CreateAPIView):
	queryset = User.objects.all()
	serializer_class = RegisterSerializer
	

class BlogView(generics.ListCreateAPIView):
	serializer_class = BlogPostSerializer
	permission_classes = [IsAuthenticated]

	def get_queryset(self):
		return BlogPost.objects.filter(user = self.request.user)
	
	def perform_create(self, serializer):
		serializer.save(user = self.request.user)
	

class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
	queryset = BlogPost.objects.all()
	serializer_class = BlogPostSerializer
	permission_classes = [IsAuthenticated, OwnershipPermission]

class CommentView(generics.ListAPIView):
	queryset = BlogCommentModel.objects.all()
	serializer_class = CommentSerializer
	
class CommentSecureView(generics.ListCreateAPIView):
	queryset = BlogCommentModel.objects.all()
	serializer_class = CommentSerializer
	permission_classes = [IsAuthenticated]

	def perform_create(self, serializer):
		serializer.save(user = self.request.user)

class CommentGetUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
	queryset = BlogCommentModel.objects.all()
	serializer_class = CommentSerializer
	permission_classes = [IsAuthenticated, OwnershipPermission]
