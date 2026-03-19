from rest_framework import serializers
from .models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Profile


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = Profile
        fields = ['college_email', 'bike_name', 'mileage']


    def validate_college_email(self, value):

        if not value.endswith("@svecw.edu.in"):
            raise serializers.ValidationError(
                "Only SVECW college emails allowed"
            )

        return value


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:

        model = User

        fields = [

            'username',
            'email',
            'password',
            'phone',
            'bike_model',
            'mileage'

        ]

    def create(self, validated_data):

        user = User.objects.create_user(

            username=validated_data['username'],

            email=validated_data['email'],

            password=validated_data['password'],

            phone=validated_data['phone'],

            bike_model=validated_data['bike_model'],

            mileage=validated_data['mileage']

        )

        return user