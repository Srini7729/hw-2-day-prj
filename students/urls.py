from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('students/', views.student_list, name='student_list'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
