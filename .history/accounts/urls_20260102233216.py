from django.urls import path
from .views import register, calculate_bmi, change_password, my_bmi_history

urlpatterns = [
    path('register/', register),
    path('bmi/', calculate_bmi),
    path('bmi-history/', my_bmi_history),
    path('change-password/', change_password),
]
