from django.contrib.auth.models import AbstractUser
from django.db import models

class Utilisateur(AbstractUser):
    ROLES = [
        ('ACCUEIL', 'Agent d\'accueil'),
        ('MEDECIN', 'Médecin'),
        ('PATIENT', 'Patient'),
    ]
    role = models.CharField(max_length=10, choices=ROLES, default='PATIENT')

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"