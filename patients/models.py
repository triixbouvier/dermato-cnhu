from django.db import models
import uuid

from django.db import models

def generer_id_patient():
    from .models import Patients
    dernier = Patients.objects.order_by('-id').first()
    if dernier:
        numero = dernier.id + 1
    else:
        numero = 1
    return f"DERM-{numero:04d}"

class Patients(models.Model):
    id_patient = models.CharField(max_length=20, unique=True, editable=False)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    adresse = models.CharField(max_length=255)
    telephone = models.CharField(max_length=20)
    poids = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    taille = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    tension = models.CharField(max_length=20, blank=True)
    GROUPE_SANGUIN = [
        ('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'), ('O+', 'O+'), ('O-', 'O-'),
        ('INC', 'Inconnu'),
    ]
    groupe_sanguin = models.CharField(max_length=5, choices=GROUPE_SANGUIN, default='INC', blank=True)

    def save(self, *args, **kwargs):
        if not self.id_patient:
            self.id_patient = generer_id_patient()
        super().save(*args, **kwargs)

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