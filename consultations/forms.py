from django import forms
from .models import Consultation,Ordonnance

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['motif', 'diagnostic', 'traitement', 'medecin_principal', 'autres_medecins']
        widgets = {
            'motif': forms.Textarea(attrs={'rows': 3}),
            'diagnostic': forms.Textarea(attrs={'rows': 3}),
            'traitement': forms.Textarea(attrs={'rows': 3}),
            'autres_medecins': forms.Textarea(attrs={'rows': 2}),
        }

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['motif', 'diagnostic', 'traitement', 'medecin_principal', 'autres_medecins']
        widgets = {
            'motif': forms.Textarea(attrs={'rows': 3}),
            'diagnostic': forms.Textarea(attrs={'rows': 3}),
            'traitement': forms.Textarea(attrs={'rows': 3}),
            'autres_medecins': forms.Textarea(attrs={'rows': 2}),
        }

class OrdonnanceForm(forms.ModelForm):
    class Meta:
        model = Ordonnance
        fields = ['contenu']
        widgets = {
            'contenu': forms.Textarea(attrs={'rows': 6}),
        }
