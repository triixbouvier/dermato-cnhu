from django.contrib import admin
from .models import AnalyseLabo

@admin.register(AnalyseLabo)
class AnalyseLaboAdmin(admin.ModelAdmin):
    list_display = ['consultation', 'description', 'statut', 'date_demande']
    list_filter = ['statut']