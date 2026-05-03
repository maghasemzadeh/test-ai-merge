from django.urls import path
from app import views

urlpatterns = [
    path('', views.home),
    path('user/', views.get_user),
    path('calc/', views.calc),
    path('login/', views.login),
]
