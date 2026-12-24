from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from .models import *

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    phone = serializers.CharField()
    age = serializers.IntegerField()
    password = serializers.CharField()
    password2 = serializers.CharField()


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()




class BookSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
        read_only_fields = ['created_at']


class AuthorSerializer(ModelSerializer):
    class Meta:
        model = Authors
        fields = '__all__'
        