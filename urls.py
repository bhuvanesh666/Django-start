from django.contrib import admin
from django.urls import path
from .views import home, about,getdata,postdata

urlpatterns = [
   
    path('home/', home),
    path('about/', about),
    path('getdata/', getdata),
    path('postdata/', postdata),
]