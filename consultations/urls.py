from django.urls import path
from . import views

urlpatterns = [
    path('<str:id_patient>/nouvelle/', views.nouvelle_consultation, name='nouvelle_consultation'),
    path('ordonnance/<int:consultation_id>/', views.ajouter_ordonnance, name='ajouter_ordonnance'),
    path('detail/<int:consultation_id>/', views.detail_consultation, name='detail_consultation'),
]