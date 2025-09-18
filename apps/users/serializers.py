from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ('id','username','email','password','full_name','address')

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','username','email','full_name','address')

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Adiciona dados extras dentro do JWT se precisar
        token['username'] = user.username
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        # Retorna também os dados do usuário na resposta do login
        data['id'] = self.user.id
        data['username'] = self.user.username
        data['email'] = self.user.email
        data['full_name'] = getattr(self.user, "full_name", "")
        data['address'] = getattr(self.user, "address", "")
        return data

class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email', 'full_name', 'address')
        
