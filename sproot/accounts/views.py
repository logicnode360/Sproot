
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView


class UserLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('main')


class UserLogoutView(LogoutView):
    next_page = 'login'


class UserRegistrationView(CreateView):
    form_class = UserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('main')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs.pop('request', None)
        return kwargs

    def form_valid(self, form):
        response = super().form_valid(form)

        login(
            self.request,
            self.object,
            backend='django.contrib.auth.backends.ModelBackend'
        )

        return response
