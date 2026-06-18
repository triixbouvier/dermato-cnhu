from django.db import models

class Patients(models.Model):
    id_patient = models.CharField(max_length=20, unique=True)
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

    antecedents_medicaux = models.TextField(blank=True, verbose_name="Antécédents médicaux")
    antecedents_chirurgicaux = models.TextField(blank=True, verbose_name="Antécédents chirurgicaux")
    antecedents_gynecologiques = models.TextField(blank=True, verbose_name="Antécédents gynécologiques")

    def __str__(self):
        return f"{self.prenom} {self.nom}"