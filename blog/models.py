from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


# Create your models here.
class BlogPost(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	title = models.CharField(max_length=200)
	content = models.TextField()
	created_at = models.DateField(auto_now_add=True)
	updated_at = models.DateField(auto_now=True)

	def __str__(self):
		return self.title
	
class BlogCommentModel(models.Model):
	blog = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='comments')
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	comments = models.TextField()
	com_created_at = models.DateField(auto_now_add=True)

	def __str__(self):
		return self.comments
