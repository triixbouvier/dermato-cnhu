from django import forms
from .models import AnalyseLabo

class AnalyseLaboForm(forms.ModelForm):
    class Meta:
        model = AnalyseLabo
        fields = ['description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ex: NFS, bilan hépatique...'}),
        }


class ResultatAnalyseForm(forms.ModelForm):
    class Meta:
        model = AnalyseLabo
        fields = ['fichier_resultat']