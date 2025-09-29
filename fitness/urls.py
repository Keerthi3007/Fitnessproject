# fitness/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('meal/', views.meal_view, name='meal'),
    path('workout/', views.workout_view, name='workout'),
    path('progress/', views.progress_view, name='progress'),
    path('track-meal/<int:meal_id>/', views.track_meal, name='track_meal'),
      # or your main view
]



