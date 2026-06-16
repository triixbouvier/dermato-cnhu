from django import forms
from .models import Patients

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patients
        fields = ['nom', 'prenom', 'date_naissance', 'telephone', 'adresse', 'poids', 'taille', 'tension', 'groupe_sanguin']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }