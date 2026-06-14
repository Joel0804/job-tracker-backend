from rest_framework import serializers
from .models import Application
from django.contrib.auth.models import User
class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = '__all__'
        read_only_fields = ['user'] # dont ask client to send user
        
class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)  #never return in response
    class Meta:
           model = User
           fields = ['username', 'password']
    
    #when serializer save is called
    def create(self, validated_data):
        user = User.objects.create_user( # create_user this ensure password is hashed
            username = validated_data['username'],
            password = validated_data['password']
        )
        return user
    
