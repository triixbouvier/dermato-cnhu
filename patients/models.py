from django.db import models
import uuid

class Patients(models.Model):
    id_patient = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    adresse = models.CharField(max_length=255)
    telephone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.prenom} {self.nom}"
    
class ConstantesVitales(models.Model):
    patient = models.ForeignKey(Patients, on_delete=models.CASCADE)
    poids = models.DecimalField(max_digits=5, decimal_places=2)
    taille = models.DecimalField(max_digits=5, decimal_places=2)
    tension = models.CharField(max_length=20)

    def __str__(self):
        return f"Constantes de {self.patient}"
    
class Consultation(models.Model):
    patient = models.ForeignKey(Patients, on_delete=models.CASCADE)
    date_consultation = models.DateTimeField(auto_now_add=True)
    motif = models.TextField()
    diagnostic = models.TextField(blank=True)
    traitement = models.TextField(blank=True)
    medecin_principal = models.CharField(max_length=150)
    autres_medecins = models.TextField(blank=True, verbose_name="Autres médecins présents")

    def __str__(self):
        return f"Consultation de {self.patient} le {self.date_consultation}"
    
class Ordonnance(models.Model):
    consultation = models.OneToOneField(Consultation, on_delete=models.CASCADE)
    contenu = models.TextField()
    date_emission = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ordonnance de {self.consultation.patient}"