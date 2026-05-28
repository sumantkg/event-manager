from django.urls import path
from .views import me, register

urlpatterns = [
    path('register/', register),
    path('me/', me),
]
