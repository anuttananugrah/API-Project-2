from django.shortcuts import render
from api.models import *
from api.serializer import *
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
# Create your views here.


class SignupViewSet(ViewSet):
    def create(self,request):
        dser=UserSerializer(data=request.data)
        if dser.is_valid():
            dser.save()
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    

class PostViewSet(ViewSet):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    def create(self,request):
        print(request.user)
        dser=PostSerializer(data=request.data)
        if dser.is_valid():
            dser.save(user=request.user)
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    def list(self,request):
        ser=PostSerializer(Post.objects.filter(user=request.user),nany=True)
        return Response(data=ser.data,status=status.HTTP_200_OK)
    def update(self,request,pk=0):
        post=Post.objects.get(id=pk)
        dser=PostSerializer(data=request.data,instance=post)
        if dser.is_valid():
            dser.save()
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    def destroy(self,request,pk=0):
        Post.objects.get(id=pk).delete()
        return Response(data={"msg":"deleted"},status=status.HTTP_200_OK)
    def retrieve(self,request,pk=0):
        ser=PostSerializer(Post.objects.get(id=pk))
        return Response(data=ser.data,status=status.HTTP_200_OK)
    
    @action(detail=True,methods=["post"])
    def add_comment(self,request,pk=0):
        post=Post.objects.get(id=pk)
        user=request.user
        dser=CommentSerializer(data=request.data)
        if dser.is_valid():
            dser.save(post=post,user=user)
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return self.response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True,methods=["get"])
    def list_comment(self,requeust,pk=0):
        post=Post.objects.get(id=pk)
        comments=Comment.objects.filter(post=post)
        ser=CommentSerializer(comments,many=True)    
        return Response(data=ser.data,status=status.HTTP_200_OK)
    
# localhost:8000/post/1/add_comment/ + POST + {"comment":"data"}
# localhost:8000/post/1/list_comment/ + GET

class FeedbackViewSet(ViewSet):
    def create(self,request):
        dser=FeedbackSerializer(data=request.data)
        if dser.is_valid():
            dser.save()
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    def list(self,request):
        ser=FeedbackSerializer(Feedback.objects.all(),many=True)
        return Response(data=ser.data,status=status.HTTP_200_OK)
    def update(sef,request,pk=0):
        model=Feedback.objects.get(id=pk)
        dser=FeedbackSerializer(data=request.data,instance=model)
        if dser.is_valid():
            dser.save()
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    def destroy(self,request,pk=0):
        Feedback.objects.get(id=pk).delete()
        return Response(data={"msg":"deletd"},status=status.HTTP_201_CREATED)
    def retrieve(self,request,pk=0):
        ser=FeedbackSerializer(Feedback.objects.get(id=pk))
        return Response(data=ser.data,status=status.HTTP_201_CREATED)        



