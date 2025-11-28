from rest_framework import serializers
from .models import Car, Human

class CarSerializers(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = "__all__"

class HumanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Human
        fields = "__all__"
