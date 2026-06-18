from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from comptes import views as comptes_views

urlpatterns = [
    path('', RedirectView.as_view(url='connexion/')),
    path('admin/', admin.site.urls),
    path('connexion/', comptes_views.connexion, name='connexion'),
    path('accueil/', comptes_views.accueil, name='accueil'),
    path('medecin/', comptes_views.medecin, name='medecin'),
    path('patient/', comptes_views.patient, name='patient'),
    path('patients/', include('patients.urls')),
    path('consultations/', include('consultations.urls')),
    path('deconnexion/', comptes_views.deconnexion, name='deconnexion'),
]