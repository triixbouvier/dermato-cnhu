from django import forms
from .models import Consultation, Ordonnance

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = [
            'medecin_principal', 'autres_medecins',
            'motif', 'histoire_maladie', 'examen_physique',
            'examens_paracliniques', 'diagnostic', 'traitement',
            'evolution_suivi', 'autres'
        ]
        widgets = {
            'autres_medecins': forms.Textarea(attrs={'rows': 2}),
            'motif': forms.Textarea(attrs={'rows': 2}),
            'histoire_maladie': forms.Textarea(attrs={'rows': 3}),
            'examen_physique': forms.Textarea(attrs={'rows': 3}),
            'examens_paracliniques': forms.Textarea(attrs={'rows': 2}),
            'diagnostic': forms.Textarea(attrs={'rows': 2}),
            'traitement': forms.Textarea(attrs={'rows': 3}),
            'evolution_suivi': forms.Textarea(attrs={'rows': 2}),
            'autres': forms.Textarea(attrs={'rows': 2}),
        }

class OrdonnanceForm(forms.ModelForm):
    class Meta:
        model = Ordonnance
        fields = ['contenu']
        widgets = {
            'contenu': forms.Textarea(attrs={'rows': 6}),
        }


class RendezVousForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['prochain_rdv']
        widgets = {
            'prochain_rdv': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }