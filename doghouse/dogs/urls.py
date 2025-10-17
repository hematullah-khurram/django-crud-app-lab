# dogs/urls.py
from django.urls import path
from . import views

app_name = "dogs"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("dogs/", views.DogListView.as_view(), name="dog_list"),
    path("dog/<int:pk>/", views.DogDetailView.as_view(), name="dog_detail"),
    path("dog/create/", views.DogCreateView.as_view(), name="dog_create"),
    path("dog/<int:pk>/update/", views.DogUpdateView.as_view(), name="dog_update"),
    path("dog/<int:pk>/delete/", views.DogDeleteView.as_view(), name="dog_delete"),

    path("toys/", views.ToyListView.as_view(), name="toy_list"),
    path("toy/<int:pk>/", views.ToyDetailView.as_view(), name="toy_detail"),
    path("dog/<int:dog_pk>/toy/create/", views.ToyCreateView.as_view(), name="toy_create"),
    path("toy/<int:pk>/update/", views.ToyUpdateView.as_view(), name="toy_update"),
    path("toy/<int:pk>/delete/", views.ToyDeleteView.as_view(), name="toy_delete"),

    path("tags/", views.TagListView.as_view(), name="tag_list"),
    path("tags/create/", views.TagCreateView.as_view(), name="tag_create"),
    path("tags/<int:pk>/update/", views.TagUpdateView.as_view(), name="tag_update"),
    path("tags/<int:pk>/delete/", views.TagDeleteView.as_view(), name="tag_delete"),

    path("signup/", views.SignUpView.as_view(), name="signup"),
]
