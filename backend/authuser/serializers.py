from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task

class Userserializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','password','username','email']

class taskserializer(serializers.ModelSerializer):
    class Meta:
        model =Task
        fields='__all__'