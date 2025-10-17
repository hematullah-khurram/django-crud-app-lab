# dogs/models.py
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Dog(models.Model):
    name = models.CharField(max_length=100)
    breed = models.CharField(max_length=100, blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="dogs")
    tags = models.ManyToManyField(Tag, blank=True, related_name="dogs")

    def __str__(self):
        return self.name

class Toy(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=30, blank=True)
    dog = models.ForeignKey(Dog, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} ({self.dog})"
