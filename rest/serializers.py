from user.models import*
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
import re


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims
        token['first_name'] = user.first_name
        # token['main_package'] = list(user.main_package.values_list('id','name', flat=True))
        # ...

        return token
    
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Include user type in the token response
        token['user_type'] = user.user_type

        return token

    def validate(self, attrs):
        data = super().validate(attrs)

        # Add custom claims
        refresh = self.get_token(self.user)

        data['refresh'] = str(refresh)
        data['access'] = str(refresh.access_token)
        data['user_type'] = self.user.user_type
        data['is_active'] = self.user.is_active

        return data


class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = Class
        fields = ['id', 'name','amount']

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = ['id', 'name']

class StudentPackageSerializer(serializers.ModelSerializer):
    course = ClassSerializer(read_only=True)  # nested course info

    class Meta:
        model = StudentPackage
        fields = ['id', 'course', 'price', 'subscription_taken_from', 'subscription_valid_till']

class StudentSerializer(serializers.ModelSerializer):
    school = SchoolSerializer(read_only=True)
    student_class = ClassSerializer(read_only=True)
    student_packages = StudentPackageSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'email', 'first_name', 'last_name', 'school', 'student_class', 'student_packages']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

    def validate_phone_number(self, value):
        if not re.match(r'^[6-9]\d{9}$', value):
            raise serializers.ValidationError("Enter a valid 10-digit Indian mobile number.")
        return value