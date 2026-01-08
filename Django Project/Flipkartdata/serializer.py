from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework import serializers
from .models import Profile


class Profileserializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True) 
    role = serializers.CharField(write_only=True)  # extra field to create profile
 # hide password in response

    class Meta:
        model = Profile
        fields = ['role']
    def create (self,validated_data):
        user = User.objects.create_user(
            role=validated_data['role']
        
    )
        return user


class Userserializer(serializers.ModelSerializer):
    #username = serializers.CharField()
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    #role = serializers.CharField()  
    role = serializers.ChoiceField(
        choices=Profile.ROLE_CHOICES
    )


    class Meta:
        model = User
        fields = ['username','password','role']
    
    def create (self,validated_data):
        role = validated_data.pop('role')
        if not role:
            raise serializers.ValidationError({"role": "This field is required."})

        # Create User
        user = User.objects.create_user(
         username=validated_data['username'],
         password=validated_data['password']
       )
        Profile.objects.create(user=user, role=role)
       
        return user



    
    