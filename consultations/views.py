from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from patients.models import Patients
from .forms import ConsultationForm

def nouvelle_consultation(request, id_patient):
    patient = get_object_or_404(Patients, id_patient=id_patient)
    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        if form.is_valid():
            consultation = form.save(commit=False)
            consultation.patient = patient
            consultation.save()
            messages.success(request, "Consultation enregistrée avec succès !")
            return redirect('detail_patient', id_patient=id_patient)
    else:
        form = ConsultationForm()
    return render(request, 'consultations/nouvelle_consultation.html', {'form': form, 'patient': patient})