from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import PatientForm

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