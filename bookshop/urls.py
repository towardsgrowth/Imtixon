from tkinter.font import names

from django.urls import path
from .views import dashboard, login_user

urlpatterns = [
    path("", dashboard, name="dashboard"),
    path('login/', login_user, name='login')
]