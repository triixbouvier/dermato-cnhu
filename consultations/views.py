from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from comptes.decorators import role_requis
from patients.models import Patients
from patients.forms import AntecedentsForm
from .models import Consultation
from .forms import ConsultationForm, OrdonnanceForm, RendezVousForm


@role_requis('MEDECIN')
def nouvelle_consultation(request, id_patient):
    patient = get_object_or_404(Patients, id_patient=id_patient)
    a_deja_consulte = patient.consultations.exists()

    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        antecedents_form = AntecedentsForm(request.POST, instance=patient)
        if not a_deja_consulte:
            form.fields.pop('evolution_suivi', None)
        if form.is_valid() and antecedents_form.is_valid():
            consultation = form.save(commit=False)
            consultation.patient = patient
            consultation.save()
            antecedents_form.save()
            messages.success(request, "Consultation enregistrée avec succès !")
            return redirect('ajouter_ordonnance', consultation_id=consultation.id)
    else:
        form = ConsultationForm()
        antecedents_form = AntecedentsForm(instance=patient)
        if not a_deja_consulte:
            form.fields.pop('evolution_suivi', None)

    return render(request, 'consultations/nouvelle_consultation.html', {
        'form': form, 'antecedents_form': antecedents_form, 'patient': patient
    })


@role_requis('MEDECIN')
def ajouter_ordonnance(request, consultation_id):
    consultation = get_object_or_404(Consultation, id=consultation_id)
    if request.method == 'POST':
        form = OrdonnanceForm(request.POST)
        if form.is_valid():
            ordonnance = form.save(commit=False)
            ordonnance.consultation = consultation
            ordonnance.save()
            messages.success(request, "Ordonnance enregistrée avec succès !")
            return redirect('detail_patient', id_patient=consultation.patient.id_patient)
    else:
        form = OrdonnanceForm()
    return render(request, 'consultations/ajouter_ordonnance.html', {'form': form, 'consultation': consultation})


@role_requis('MEDECIN')
def detail_consultation(request, consultation_id):
    consultation = get_object_or_404(Consultation, id=consultation_id)
    return render(request, 'consultations/detail_consultation.html', {'consultation': consultation})

@role_requis('MEDECIN')
def nouvelle_consultation(request, id_patient):
    patient = get_object_or_404(Patients, id_patient=id_patient)
    a_deja_consulte = patient.consultations.exists()

    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        antecedents_form = AntecedentsForm(request.POST, instance=patient)
        if not a_deja_consulte:
            form.fields.pop('evolution_suivi', None)
        if form.is_valid() and antecedents_form.is_valid():
            consultation = form.save(commit=False)
            consultation.patient = patient
            consultation.save()
            antecedents_form.save()
            messages.success(request, "Consultation enregistrée avec succès !")
            return redirect('proposer_rdv', consultation_id=consultation.id)
    else:
        form = ConsultationForm()
        antecedents_form = AntecedentsForm(instance=patient)
        if not a_deja_consulte:
            form.fields.pop('evolution_suivi', None)

    return render(request, 'consultations/nouvelle_consultation.html', {
        'form': form, 'antecedents_form': antecedents_form, 'patient': patient
    })


@role_requis('MEDECIN')
def proposer_rdv(request, consultation_id):
    consultation = get_object_or_404(Consultation, id=consultation_id)
    if request.method == 'POST':
        if request.POST.get('choix') == 'oui':
            form = RendezVousForm(request.POST, instance=consultation)
            if form.is_valid():
                form.save()
                messages.success(request, "Rendez-vous programmé !")
                return redirect('ajouter_ordonnance', consultation_id=consultation.id)
        else:
            return redirect('ajouter_ordonnance', consultation_id=consultation.id)
    form = RendezVousForm(instance=consultation)
    return render(request, 'consultations/proposer_rdv.html', {'form': form, 'consultation': consultation})