from django.contrib import admin

# Register your models here.
from .models import Car, Human

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    model = Car

@admin.register(Human)
class HumanAdmin(admin.ModelAdmin):
    model = Human 