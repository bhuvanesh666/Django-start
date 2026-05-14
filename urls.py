from django.contrib import admin
from django.urls import path
from .views import home, about,getdata,postdata,all,search,deletes,update

urlpatterns = [
   
    path('home/', home),
    path('about/', about),
    path('getdata/', getdata),
    path('postdata/', postdata),
    path('search/', search, name='search'),
    path('all/',all, name='all'),
    path('delete/<int:id>/',deletes, name='delete'),
    path('update/<int:id>/', update, name='update'),
]







