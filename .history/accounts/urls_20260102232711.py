from django.urls import path
from .views import register, calculate_bmi, change_password

urlpatterns = [
    path('register/', register),
    path('bmi/', calculate_bmi),
    path('change-password/', change_password),
]
