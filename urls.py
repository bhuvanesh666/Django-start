from django.contrib import admin
from django.urls import path
from .views import home, about,getdata,postdata,all

urlpatterns = [
   
    path('home/', home),
    path('about/', about),
    path('getdata/', getdata),
    path('postdata/', postdata),
    path('all/', all),
]