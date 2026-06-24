from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .decorators import role_requis


def connexion(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.role == 'ACCUEIL':
                return redirect('accueil')
            elif user.role == 'MEDECIN':
                return redirect('medecin')
            elif user.role == 'PATIENT':
                return redirect('patient')
    else:
        form = AuthenticationForm()
    return render(request, 'connexion.html', {'form': form})


@role_requis('ACCUEIL')
def accueil(request):
    from analyses.models import AnalyseLabo
    from patients.models import Patients
    from consultations.models import Consultation
    from django.utils import timezone

    analyses_en_attente = AnalyseLabo.objects.filter(statut='ATTENTE')
    notifications = AnalyseLabo.objects.filter(statut='RECU', accueil_notifie=False)
    total_patients = Patients.objects.count()
    rdv_a_venir = Consultation.objects.filter(prochain_rdv__gte=timezone.now()).order_by('prochain_rdv')

    return render(request, 'accueil.html', {
        'analyses_en_attente': analyses_en_attente,
        'notifications': notifications,
        'total_patients': total_patients,
        'rdv_a_venir': rdv_a_venir,
    })

@role_requis('MEDECIN')
def medecin(request):
    return render(request, 'medecin.html')


@role_requis('PATIENT')
def patient(request):
    dossier = request.user.patient
    analyses_en_attente = []
    if dossier:
        from analyses.models import AnalyseLabo
        analyses_en_attente = AnalyseLabo.objects.filter(
            consultation__patient=dossier, statut='ATTENTE'
        )
    return render(request, 'patient.html', {'dossier': dossier, 'analyses_en_attente': analyses_en_attente})

def deconnexion(request):
    logout(request)
    return redirect('connexion')