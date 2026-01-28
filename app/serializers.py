from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import *
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import check_password




class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'ism', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            ism=validated_data['ism'],
            password=validated_data['password']
        )
        return user



class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(email=data['email'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Email yoki parol noto‘g‘ri!")
        data['user'] = user
        return data


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'nomi', 'tavsifi', 'egasi', 'yaratilgan_sana']
        read_only_fields = ['id', 'egasi', 'yaratilgan_sana']    




User = get_user_model()

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        try:
            user = User.objects.get(email=data['email'])
        except User.DoesNotExist:
            raise serializers.ValidationError("Email yoki parol noto‘g‘ri!")

        if not check_password(data['password'], user.password):
            raise serializers.ValidationError("Email yoki parol noto‘g‘ri!")

        data['user'] = user
        return data     


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            'id', 'nomi', 'tavsifi', 'holati', 'ustuvorligi',
            'loyiha', 'ijrochi', 'muddat', 'yaratilgan_sana'
        ]
        read_only_fields = ['id', 'ijrochi', 'yaratilgan_sana']  


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'              
