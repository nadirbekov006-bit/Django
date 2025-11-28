from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.

class Car(models.Model):
    CONDITION_CHOICES = [
        ("new", "Новая"),
        ("used", "Б/у"),
    ]

    manufacturer = models.CharField(max_length=100, verbose_name="BMW")
    model_name = models.CharField(max_length=100, verbose_name="BMW")
    body_type = models.CharField(max_length=50, verbose_name="E60")
    engine_volume = models.DecimalField(max_digits=4, decimal_places=1, verbose_name="2,5 l")
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, verbose_name="Состояние Самалёт")
    license_plate = models.CharField(max_length=20, blank=True, null=True, verbose_name="   555 OXX")
    photo = models.ImageField(upload_to="cars/", verbose_name="https://www.reddit.com/r/BMW/comments/1cvjzos/is_a_bmw_e60_a_good_bmw_to_purchase_for_my_first/?tl=ru#lightbox")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="2018")
    color = models.CharField("color , черный")
    def clean(self):
        if self.condition == "used" and not self.license_plate:
            raise ValidationError({"license_plate": "автомобиля требуется гос номер"})
        if self.condition == "new" and self.license_plate:
            raise ValidationError({"license_plate": "Новый автомобиль"})

    def str(self):
        return f"{self.manufacturer} {self.model_name} [{self.vin}]"



    class Meta:
        verbose_name = "BMW e60"
        # verbose_name_plural = ""
        ordering = ("-created_at",)
    

    class Meta:
        verbose_name = "Машин"
        verbose_name_plural = "Машины"


class Human(models.Model):
    name = models.CharField("urmat", max_length=50, help_text="как вас завут")
    surname = models.CharField("nadirbekov", max_length=50, help_text="ведите ваш фамилию")
    age = models.CharField("19", max_length=10, help_text="введите ваш возраст")

