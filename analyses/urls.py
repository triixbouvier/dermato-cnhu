from django.urls import path
from . import views

urlpatterns = [
    path('demander/<int:consultation_id>/', views.demander_analyse, name='demander_analyse'),
    path('upload/<int:analyse_id>/', views.uploader_resultat_patient, name='uploader_resultat_patient'),
    path('upload-accueil/<int:analyse_id>/', views.uploader_resultat_accueil, name='uploader_resultat_accueil'),
    path('notifie/<int:analyse_id>/', views.marquer_notifie, name='marquer_notifie'),
]