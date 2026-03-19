from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from users.models import Profile

from .models import Ride
from .serializers import RideSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_ride(request):

    try:
        profile = Profile.objects.get(user=request.user)

    except Profile.DoesNotExist:
        return Response({"error": "Create profile first"})


    distance = float(request.data['distance'])

    petrol_price = float(request.data['petrol_price'])

    seats = int(request.data['available_seats'])


    mileage = profile.mileage


    total_cost = (distance / mileage) * petrol_price


    cost_per_person = total_cost / seats


    ride = Ride.objects.create(

        rider=request.user,

        source_name=request.data['source_name'],

        source_lat=request.data['source_lat'],

        source_lng=request.data['source_lng'],

        destination_name=request.data['destination_name'],

        destination_lat=request.data['destination_lat'],

        destination_lng=request.data['destination_lng'],

        distance=distance,

        petrol_price=petrol_price,

        available_seats=seats,

        cost_per_person=cost_per_person

    )


    serializer = RideSerializer(ride)


    return Response(serializer.data)
# Create your views here.
