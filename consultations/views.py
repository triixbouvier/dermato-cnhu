from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from comptes.decorators import role_requis
from patients.models import Patients
from patients.forms import AntecedentsForm
from .models import Consultation
from .forms import ConsultationForm, OrdonnanceForm, RendezVousForm


@role_requis('MEDECIN')
def nouvelle_consultation(request, id_patient):
    from django.utils import timezone
    patient = get_object_or_404(Patients, id_patient=id_patient)
    a_deja_consulte = patient.consultations.exists()

    # Vérifier si un RDV a été raté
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

    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        antecedents_form = AntecedentsForm(request.POST, instance=patient)
        if not a_deja_consulte:
            form.fields.pop('evolution_suivi', None)
        if form.is_valid() and antecedents_form.is_valid():
            request.session['consultation_data'] = form.cleaned_data
            request.session['antecedents_data'] = {
                'antecedents_medicaux': antecedents_form.cleaned_data.get('antecedents_medicaux', ''),
                'antecedents_chirurgicaux': antecedents_form.cleaned_data.get('antecedents_chirurgicaux', ''),
                'antecedents_gynecologiques': antecedents_form.cleaned_data.get('antecedents_gynecologiques', ''),
            }
            request.session['patient_id'] = patient.id_patient
            return redirect('apercu_consultation')
    else:
        form = ConsultationForm()
        antecedents_form = AntecedentsForm(instance=patient)
        if not a_deja_consulte:
            form.fields.pop('evolution_suivi', None)

    return render(request, 'consultations/nouvelle_consultation.html', {
        'form': form, 'antecedents_form': antecedents_form,
        'patient': patient, 'rdv_rate': rdv_rate,
    })

@role_requis('MEDECIN')
def apercu_consultation(request):
    consultation_data = request.session.get('consultation_data')
    antecedents_data = request.session.get('antecedents_data')
    patient_id = request.session.get('patient_id')

    if not consultation_data or not patient_id:
        messages.error(request, "Aucune consultation en attente de confirmation.")
        return redirect('rechercher_patient')

    patient = get_object_or_404(Patients, id_patient=patient_id)

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'confirmer':
            consultation = Consultation.objects.create(patient=patient, **consultation_data)
            for champ, valeur in antecedents_data.items():
                setattr(patient, champ, valeur)
            patient.save()

            del request.session['consultation_data']
            del request.session['antecedents_data']
            del request.session['patient_id']

            messages.success(request, "Consultation enregistrée avec succès !")
            return redirect('proposer_rdv', consultation_id=consultation.id)

        elif action == 'enregistrer_modif':
            a_deja_consulte = patient.consultations.exists()
            form = ConsultationForm(request.POST)
            antecedents_form = AntecedentsForm(request.POST, instance=patient)
            if not a_deja_consulte:
                form.fields.pop('evolution_suivi', None)
            if form.is_valid() and antecedents_form.is_valid():
                request.session['consultation_data'] = form.cleaned_data
                request.session['antecedents_data'] = {
                    'antecedents_medicaux': antecedents_form.cleaned_data.get('antecedents_medicaux', ''),
                    'antecedents_chirurgicaux': antecedents_form.cleaned_data.get('antecedents_chirurgicaux', ''),
                    'antecedents_gynecologiques': antecedents_form.cleaned_data.get('antecedents_gynecologiques', ''),
                }
                messages.success(request, "Modifications enregistrées.")
                return redirect('apercu_consultation')
            return render(request, 'consultations/modifier_consultation.html', {
                'form': form, 'antecedents_form': antecedents_form, 'patient': patient
            })

        elif action == 'modifier':
            a_deja_consulte = patient.consultations.exists()
            form = ConsultationForm(initial=consultation_data)
            antecedents_form = AntecedentsForm(initial=antecedents_data, instance=patient)
            if not a_deja_consulte:
                form.fields.pop('evolution_suivi', None)
            return render(request, 'consultations/modifier_consultation.html', {
                'form': form, 'antecedents_form': antecedents_form, 'patient': patient
            })

    return render(request, 'consultations/apercu_consultation.html', {
        'consultation_data': consultation_data,
        'antecedents_data': antecedents_data,
        'patient': patient,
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