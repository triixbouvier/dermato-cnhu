from django.db import models
from consultations.models import Consultation


class AnalyseLabo(models.Model):
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE, related_name='analyses')
    description = models.TextField(verbose_name="Analyses demandées")
    date_demande = models.DateTimeField(auto_now_add=True)

    STATUTS = [
        ('ATTENTE', 'En attente de résultat'),
        ('RECU', 'Résultat reçu'),
    ]
    statut = models.CharField(max_length=10, choices=STATUTS, default='ATTENTE')

    fichier_resultat = models.FileField(upload_to='resultats_labo/', null=True, blank=True)
    date_upload = models.DateTimeField(null=True, blank=True)

    UPLOAD_PAR_CHOICES = [
        ('PATIENT', 'Patient'),
        ('ACCUEIL', 'Agent d\'accueil'),
    ]
    uploade_par = models.CharField(max_length=10, choices=UPLOAD_PAR_CHOICES, blank=True)

    accueil_notifie = models.BooleanField(default=False)

    def __str__(self):
        return f"Analyse pour {self.consultation.patient} — {self.get_statut_display()}"