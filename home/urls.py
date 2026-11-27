from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    path('',views.index,name='home'),
    path('places',views.places,name='places'),
    path('Suites',views.Suites,name='Suites'),
    path('login',views.login,name='log in'),
    path('index',views.index,name='home'),
    path('register',views.register,name='new user'),
]
