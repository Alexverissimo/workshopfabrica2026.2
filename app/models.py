from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class Usuario(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=254, unique=True)
    age = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(170)
        ]
    )
    password = models.CharField(max_length=128)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Historico(models.Model):
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE
    )
    team_name = models.CharField(max_length=100)

    def __str__(self):
        return self.team_name
