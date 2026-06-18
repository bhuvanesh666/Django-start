from django.contrib import admin
from django.urls import path
from .views import  home, about,user_login,getdata,login,postdata,all,search,deletes, update_student ,add_student, upload_photo,allphotos,register, user_logout,view,addtocards,viewcards

urlpatterns = [
   
    path('home/', home),
    path('about/', about),
    path('getdata/', getdata),
    path('postdata/', postdata),
    path('search/', search, name='search'),
    path('all',all, name='all'),
    path('delete/<int:id>/',deletes, name='delete'),
    path('updates/<int:id>/',update_student, name='update_student'),
    path("add/",add_student, name='add_student'),
    path('upload_photo/', upload_photo, name='upload_photo'),
    path('allphotos/', allphotos, name='allphotos'),
    path('register/', register, name='register'),
    path('view/', view, name='view'),
    path('', home, name='home'),
    path('login/', user_login, name='user_login'),
    path('logout/', user_logout, name='user_logout'),
    path('addtocards/<cid>/<pid>/', addtocards,name='addtocards' ),
    path('viewcards/', viewcards, name='viewcards'),
]







