"""
URL configuration for atividaderevisao01 project.
"""
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('sucesso/', views.sucesso, name='sucesso'),
    path('login/', views.login, name='login'),
    path('perfil/', views.perfil, name='perfil'),
]
