from django.urls import path
from .views import create_ride

urlpatterns = [

    path('create/', create_ride),

]