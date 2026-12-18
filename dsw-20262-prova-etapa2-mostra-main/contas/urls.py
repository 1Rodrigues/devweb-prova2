from django.urls import include, path

from django.contrib.auth.views import LoginView, LogoutView
from .views import SignUpView

app_name = 'contas'
urlpatterns = [
    
    path("login/", LoginView.as_view(
        template_name="contas/login.html",
    ), name='login'),

     path("logout/", LogoutView.as_view(), name = 'logout'),
     path("signup/", SignUpView.as_view(), name = 'signup')

]