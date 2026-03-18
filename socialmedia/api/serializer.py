from rest_framework import serializers
from api.models import *
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["username","email","password"]
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
        
class UsernameSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["username"]
        
class CommentSerializer(serializers.ModelSerializer):
    user=UsernameSerializer(read_only=True)
    class Meta:
        model=Comment
        fields="__all__"
        read_only_fields=["post","user","created_at"]

class PostSerializer(serializers.ModelSerializer):
    comments=CommentSerializer(many=True,read_only=True)
    class Meta:
        model=Post
        fields="__all__"
        read_only_fields=["user","created_at","comments"]

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model=Feedback
        fields="__all__"
        read_only_fields=["created_at"]