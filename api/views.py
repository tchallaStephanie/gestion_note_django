from django.shortcuts import render
from django.urls import path
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import serializers, status
# Create your views here.


# Serializers define the API representation.


class UserSerializer (serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','email','is_staff']

@api_view(["GET"])
def users_api_view(request):
    try : 
        users=User.objects.all()
    #data=[
        #{
           # "username":User.username,
           # "email":User.email,
        #}
    #]

        user_json=UserSerializer(users,many=True).data
        return Response(data=user_json,status=status.HTTP_204_NO_CONTENT)
    except Exception as e:
        return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)