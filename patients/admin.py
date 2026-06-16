from django.contrib import admin
from .models import Patients, ConstantesVitales, Consultation, Ordonnance

class PatientsAdmin(admin.ModelAdmin):
    readonly_fields = ['id_patient']

admin.site.register(Patients, PatientsAdmin)
admin.site.register(ConstantesVitales)
admin.site.register(Consultation)
admin.site.register(Ordonnance)