from django.urls import path
from .views import BlogView, BlogDetailView, CommentView, PublicBlogsView, PublicBlogDetailView, RegisterView, CommentGetUpdateDelete
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
	path('register/', RegisterView.as_view(), name='register'),
	path('login/', TokenObtainPairView.as_view(), name='login' ),
	path('blogs/', PublicBlogsView.as_view(), name='blogs'),
	path('blogs/<int:pk>/', PublicBlogDetailView.as_view(), name='blogs_detail'),
	path('myblogs/', BlogView.as_view(), name='myblogs' ),
	path('myblogs/<int:pk>/', BlogDetailView.as_view(), name='myblogs_detail' ),
	path('comments', CommentView.as_view(), name='comments' ),
	path('comments/<int:pk>/', CommentGetUpdateDelete.as_view(), name='comments_detail')

]