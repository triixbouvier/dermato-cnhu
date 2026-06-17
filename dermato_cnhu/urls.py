from django.contrib import admin
from django.urls import path, include
from comptes import views as comptes_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('connexion/', comptes_views.connexion, name='connexion'),
    path('accueil/', comptes_views.accueil, name='accueil'),
    path('medecin/', comptes_views.medecin, name='medecin'),
    path('patient/', comptes_views.patient, name='patient'),
    path('patients/', include('patients.urls')),
    path('consultations/', include('consultations.urls')),
]