from django.urls import path
from . import views

urlpatterns = [
    path('', views.signin_view, name='home'),
    path('signin/', views.signin_view, name='signin'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('signout/', views.signout_view, name='signout'),
]
