from django import forms
from .models import Patients

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patients
        fields = ['id_patient', 'nom', 'prenom', 'date_naissance', 'telephone', 'adresse', 'poids', 'taille', 'tension', 'groupe_sanguin']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }


class AntecedentsForm(forms.ModelForm):
    class Meta:
        model = Patients
        fields = ['antecedents_medicaux', 'antecedents_chirurgicaux', 'antecedents_gynecologiques']
        widgets = {
            'antecedents_medicaux': forms.Textarea(attrs={'rows': 2}),
            'antecedents_chirurgicaux': forms.Textarea(attrs={'rows': 2}),
            'antecedents_gynecologiques': forms.Textarea(attrs={'rows': 2}),
        }