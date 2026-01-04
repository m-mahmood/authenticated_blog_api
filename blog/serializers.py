from rest_framework import serializers
from .models import BlogPost, BlogCommentModel
from django.contrib.auth import get_user_model
User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
	password = serializers.CharField(write_only = True)
	class Meta:
		model = User
		fields = ('username','email','password')

	def create(self, validated_data):
		user = User.objects.create_user(**validated_data
		)
		return user

class CommentSerializer(serializers.ModelSerializer):
	class Meta:
		model = BlogCommentModel
		fields = "__all__"
		read_only_fields = ['user']

class BlogPostSerializer(serializers.ModelSerializer):
	comments = CommentSerializer(many = True, read_only = True)
	class Meta:
		model = BlogPost
		fields = "__all__"

