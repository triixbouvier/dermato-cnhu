from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from comptes.decorators import role_requis
from consultations.models import Consultation
from .forms import AnalyseLaboForm


@role_requis('MEDECIN')
def demander_analyse(request, consultation_id):
    consultation = get_object_or_404(Consultation, id=consultation_id)
    if request.method == 'POST':
        form = AnalyseLaboForm(request.POST)
        if form.is_valid():
            analyse = form.save(commit=False)
            analyse.consultation = consultation
            analyse.save()
            messages.success(request, "Demande d'analyse enregistrée !")
            return redirect('detail_consultation', consultation_id=consultation.id)
    else:
        form = AnalyseLaboForm()
    return render(request, 'analyses/demander_analyse.html', {'form': form, 'consultation': consultation})

from django.utils import timezone
from .models import AnalyseLabo
from .forms import AnalyseLaboForm, ResultatAnalyseForm


@role_requis('PATIENT')
def uploader_resultat_patient(request, analyse_id):
    analyse = get_object_or_404(AnalyseLabo, id=analyse_id)
    # Sécurité : vérifier que l'analyse appartient bien au patient connecté
    if analyse.consultation.patient != request.user.patient:
        messages.error(request, "Accès refusé.")
        return redirect('patient')

    if request.method == 'POST':
        form = ResultatAnalyseForm(request.POST, request.FILES, instance=analyse)
        if form.is_valid():
            analyse = form.save(commit=False)
            analyse.statut = 'RECU'
            analyse.uploade_par = 'PATIENT'
            analyse.date_upload = timezone.now()
            analyse.accueil_notifie = False
            analyse.save()
            messages.success(request, "Résultat envoyé avec succès !")
            return redirect('patient')
    else:
        form = ResultatAnalyseForm(instance=analyse)
    return render(request, 'analyses/uploader_resultat.html', {'form': form, 'analyse': analyse})

@role_requis('ACCUEIL')
def uploader_resultat_accueil(request, analyse_id):
    analyse = get_object_or_404(AnalyseLabo, id=analyse_id)
    if request.method == 'POST':
        form = ResultatAnalyseForm(request.POST, request.FILES, instance=analyse)
        if form.is_valid():
            analyse = form.save(commit=False)
            analyse.statut = 'RECU'
            analyse.uploade_par = 'ACCUEIL'
            analyse.date_upload = timezone.now()
            analyse.accueil_notifie = True  # déjà traité par l'accueil
            analyse.save()
            messages.success(request, "Résultat enregistré avec succès !")
            return redirect('accueil')
    else:
        form = ResultatAnalyseForm(instance=analyse)
    return render(request, 'analyses/uploader_resultat.html', {'form': form, 'analyse': analyse})

@role_requis('ACCUEIL')
def marquer_notifie(request, analyse_id):
    analyse = get_object_or_404(AnalyseLabo, id=analyse_id)
    analyse.accueil_notifie = True
    analyse.save()
    messages.success(request, "Notification traitée.")
    return redirect('accueil')