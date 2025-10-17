# dogs/views.py
from django.shortcuts import redirect, render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
from .models import Dog, Toy, Tag
from .forms import ToyForm, DogForm, TagForm, SignupForm

User = get_user_model()



class HomeView(ListView):
    model = Dog
    template_name = "dogs/home.html"
    context_object_name = "dogs"

class DogListView(ListView):
    model = Dog
    template_name = "dogs/dog_list.html"
    context_object_name = "dogs"

class DogDetailView(DetailView):
    model = Dog
    template_name = "dogs/dog_detail.html"
    context_object_name = "dog"

class DogCreateView(LoginRequiredMixin, CreateView):
    model = Dog
    form_class = DogForm
    template_name = "dogs/dog_form.html"
    success_url = reverse_lazy("dogs:dog_list")

    def form_valid(self, form):
        # set owner to logged-in user
        form.instance.owner = self.request.user
        return super().form_valid(form)

class DogUpdateView(LoginRequiredMixin, UpdateView):
    model = Dog
    form_class = DogForm
    template_name = "dogs/dog_form.html"
    success_url = reverse_lazy("dogs:dog_list")

class DogDeleteView(LoginRequiredMixin, DeleteView):
    model = Dog
    template_name = "dogs/dog_confirm_delete.html"
    success_url = reverse_lazy("dogs:dog_list")

class ToyListView(ListView):
    model = Toy
    template_name = "dogs/toy_list.html"
    context_object_name = "toys"

class ToyDetailView(DetailView):
    model = Toy
    template_name = "dogs/toy_detail.html"
    context_object_name = "toy"

class ToyCreateView(LoginRequiredMixin, CreateView):
    model = Toy
    form_class = ToyForm
    template_name = "dogs/toy_form.html"

    def form_valid(self, form):
        dog_pk = self.kwargs.get("dog_pk")
        dog = get_object_or_404(Dog, pk=dog_pk)
        form.instance.dog = dog
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("dogs:dog_detail", kwargs={"pk": self.kwargs.get("dog_pk")})

class ToyUpdateView(LoginRequiredMixin, UpdateView):
    model = Toy
    form_class = ToyForm
    template_name = "dogs/toy_form.html"

    def get_success_url(self):
        return reverse_lazy("dogs:dog_detail", kwargs={"pk": self.object.dog.pk})

class ToyDeleteView(LoginRequiredMixin, DeleteView):
    model = Toy
    template_name = "dogs/toy_confirm_delete.html"

    def get_success_url(self):
        return reverse_lazy("dogs:dog_detail", kwargs={"pk": self.object.dog.pk})

class TagListView(ListView):
    model = Tag
    template_name = "dogs/tag_list.html"
    context_object_name = "tags"

class TagCreateView(LoginRequiredMixin, CreateView):
    model = Tag
    form_class = TagForm
    template_name = "dogs/tag_form.html"
    success_url = reverse_lazy("dogs:tag_list")

class TagUpdateView(LoginRequiredMixin, UpdateView):
    model = Tag
    form_class = TagForm
    template_name = "dogs/tag_form.html"
    success_url = reverse_lazy("dogs:tag_list")

class TagDeleteView(LoginRequiredMixin, DeleteView):
    model = Tag
    template_name = "dogs/tag_confirm_delete.html"
    success_url = reverse_lazy("dogs:tag_list")


class SignUpView(View):
    def get(self, request):
        form = SignupForm()
        return render(request, "dogs/signup.html", {"form": form})

    def post(self, request):
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
        return render(request, "dogs/signup.html", {"form": form})