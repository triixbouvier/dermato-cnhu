from django.urls import path
from . import views

urlpatterns = [
    path('demander/<int:consultation_id>/', views.demander_analyse, name='demander_analyse'),
]