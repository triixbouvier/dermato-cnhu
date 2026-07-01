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
    from django.core.paginator import Paginator
    query = request.GET.get('q', '')
    page_number = request.GET.get('page', 1)

    if query:
        patients = Patients.objects.filter(
            nom__icontains=query
        ) | Patients.objects.filter(
            prenom__icontains=query
        ) | Patients.objects.filter(
            id_patient__icontains=query
        )
    else:
        patients = Patients.objects.all().order_by('nom')

    paginator = Paginator(patients, 10)
    page = paginator.get_page(page_number)

    return render(request, 'patients/rechercher_patient.html', {
        'patients': page,
        'query': query,
        'paginator': paginator,
    })

@role_requis('ACCUEIL', 'MEDECIN')
def detail_patient(request, id_patient):
    from django.utils import timezone
    patient = get_object_or_404(Patients, id_patient=id_patient)

    rdv_rate = None
    derniere_consultation = patient.consultations.first()
    if derniere_consultation and derniere_consultation.prochain_rdv:
        rdv = derniere_consultation.prochain_rdv
        if rdv < timezone.now():
            consultation_apres = patient.consultations.filter(
                date_consultation__gt=rdv
            ).exists()
            if not consultation_apres:
                rdv_rate = rdv

    return render(request, 'patients/detail_patient.html', {
        'patient': patient,
        'rdv_rate': rdv_rate,
    })