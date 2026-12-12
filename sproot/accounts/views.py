from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth import login

# Create your views here.

from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy

class UserLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('main')


class UserLogoutView(LogoutView):
    next_page = "login"

class UserRegistrationView(CreateView, LoginView):
    form_class = UserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('main')
    redirect_authenticated_user = True

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response
    