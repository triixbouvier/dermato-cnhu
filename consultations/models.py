from django.db import models
from patients.models import Patients

class Consultation(models.Model):
    patient = models.ForeignKey(Patients, on_delete=models.CASCADE, related_name='consultations')
    date_consultation = models.DateTimeField(auto_now_add=True)
    motif = models.TextField()
    diagnostic = models.TextField(blank=True)
    traitement = models.TextField(blank=True)
    medecin_principal = models.CharField(max_length=150)
    autres_medecins = models.TextField(blank=True, verbose_name="Autres médecins présents")

    def __str__(self):
        return f"Consultation de {self.patient} le {self.date_consultation}"


class Ordonnance(models.Model):
    consultation = models.OneToOneField(Consultation, on_delete=models.CASCADE, related_name='ordonnance')
    contenu = models.TextField()
    date_emission = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ordonnance de {self.consultation.patient}"