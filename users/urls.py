from django.urls import path
from django.contrib.auth.views import LogoutView, LoginView
from .views import home, permission, register

urlpatterns = [
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(template_name='logout.html'), name='logout'),
    path('home/', home, name='home'),
    path('permission/', permission, name='permission'),
    path('register/', register, name='register'),
]