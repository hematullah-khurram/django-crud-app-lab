# dogs/forms.py
from django import forms
from .models import Toy, Dog, Tag
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class DogForm(forms.ModelForm):
    class Meta:
        model = Dog
        fields = ["name", "breed", "age", "tags"]

class ToyForm(forms.ModelForm):
    class Meta:
        model = Toy
        fields = ["name", "color"]

class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ["name"]

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
