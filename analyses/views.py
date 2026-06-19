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