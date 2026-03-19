from django.shortcuts import render
from rest_framework import generics
from .models import User
from .serializers import RegisterSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Profile
from .serializers import ProfileSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_profile(request):

    if Profile.objects.filter(user=request.user).exists():
        return Response({"error": "Profile already exists"})


    serializer = ProfileSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save(user=request.user)

        return Response(serializer.data)


    return Response(serializer.errors)


class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer

# Create your views here.
