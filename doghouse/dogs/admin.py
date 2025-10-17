# dogs/admin.py
from django.contrib import admin
from .models import Dog, Toy, Tag

@admin.register(Dog)
class DogAdmin(admin.ModelAdmin):
    list_display = ("name", "breed", "age", "owner")
    filter_horizontal = ("tags",)

@admin.register(Toy)
class ToyAdmin(admin.ModelAdmin):
    list_display = ("name", "dog", "color")

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
