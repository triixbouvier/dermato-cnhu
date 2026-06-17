from django.contrib import admin
from .models import Patients

class PatientsAdmin(admin.ModelAdmin):
    readonly_fields = ['id_patient']

admin.site.register(Patients, PatientsAdmin)