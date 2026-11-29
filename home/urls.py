from django.urls import path
from home import views

urlpatterns = [
    path('', views.index, name='home'),
    path('places', views.places, name='places'),
    path('login', views.login, name='login'),
    path('index', views.index, name='index'),
    path('register', views.register, name='register'),

    path('signup/', views.signup_page, name='signup'),
    path('api/signup/', views.signup_api, name='signup_api'),
]