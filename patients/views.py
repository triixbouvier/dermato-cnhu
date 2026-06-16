from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import PatientForm
from .models import Patients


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

def detail_patient(request, id_patient):
    patient = Patients.objects.get(id_patient=id_patient)
    return render(request, 'patients/detail_patient.html', {'patient': patient})