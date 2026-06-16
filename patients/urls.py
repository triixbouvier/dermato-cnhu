from django.urls import path
from . import views

urlpatterns = [
    path('creer/', views.creer_patient, name='creer_patient'),
]