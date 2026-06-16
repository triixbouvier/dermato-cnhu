from django.urls import path
from . import views

urlpatterns = [
    path('creer/', views.creer_patient, name='creer_patient'),
    path('rechercher/', views.rechercher_patient, name='rechercher_patient'),
]