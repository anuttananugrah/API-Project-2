from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Post(models.Model):
    caption=models.CharField(max_length=100)
    photo=models.ImageField(upload_to="poste_photos")
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)

class Comment(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name="comments")
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    comment=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.comment
    
class Feedback(models.Model):
    email=models.EmailField(max_length=100)
    feedback=models.CharField(max_length=500)
    created_at=models.DateTimeField(auto_now_add=True)