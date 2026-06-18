from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from comptes.decorators import role_requis
from .forms import PatientForm
from .models import Patients


@role_requis('ACCUEIL')
def creer_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient créé avec succès !")
            return redirect('accueil')
    else:
        form = PatientForm()
    return render(request, 'patients/creer_patient.html', {'form': form})


@role_requis('ACCUEIL', 'MEDECIN')
def rechercher_patient(request):
    patients = []
    query = request.GET.get('q', '')
    if query:
        patients = Patients.objects.filter(
            nom__icontains=query
        ) | Patients.objects.filter(
            prenom__icontains=query
        ) | Patients.objects.filter(
            id_patient__icontains=query
        )
    return render(request, 'patients/rechercher_patient.html', {'patients': patients, 'query': query})


@role_requis('ACCUEIL', 'MEDECIN')
def detail_patient(request, id_patient):
    patient = get_object_or_404(Patients, id_patient=id_patient)
    return render(request, 'patients/detail_patient.html', {'patient': patient})