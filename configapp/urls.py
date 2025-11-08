from .views import *
from django.urls import path

urlpatterns = [
    path('' , index , name='home'),
    path('about/', about, name='about'),
    path('book/' , book , name='book'),
    path('menu/' , menu , name='menu'),
]