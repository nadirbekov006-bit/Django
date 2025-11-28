from django.shortcuts import render
from rest_framework import generics
from .serializers import *
from .models import Car, Human

class CarView(generics.ListAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializers

class HumanView(generics.ListAPIView):
    queryset = Human.objects.all()
    serializer_class = HumanSerializer


