from django.db import models
from patients.models import Patients

class Consultation(models.Model):
    patient = models.ForeignKey(Patients, on_delete=models.CASCADE, related_name='consultations')
    date_consultation = models.DateTimeField(auto_now_add=True)
    medecin_principal = models.CharField(max_length=150)
    autres_medecins = models.TextField(blank=True, verbose_name="Autres médecins présents")

    motif = models.TextField(verbose_name="Motif de consultation")
    histoire_maladie = models.TextField(blank=True, verbose_name="Histoire de la maladie")
    examen_physique = models.TextField(blank=True, verbose_name="Examen physique")
    examens_paracliniques = models.TextField(blank=True, verbose_name="Examens paracliniques")
    diagnostic = models.TextField(blank=True, verbose_name="Diagnostic")
    traitement = models.TextField(blank=True, verbose_name="Traitement")
    evolution_suivi = models.TextField(blank=True, verbose_name="Évolution / Suivi")
    autres = models.TextField(blank=True, verbose_name="Autres observations")

    prochain_rdv = models.DateTimeField(null=True, blank=True, verbose_name="Prochain rendez-vous")

    class Meta:
        ordering = ['-date_consultation']

    def __str__(self):
        return f"Consultation de {self.patient} le {self.date_consultation}"

class Ordonnance(models.Model):
    consultation = models.OneToOneField(Consultation, on_delete=models.CASCADE, related_name='ordonnance')
    contenu = models.TextField()
    date_emission = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ordonnance de {self.consultation.patient}"