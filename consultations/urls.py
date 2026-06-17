from django.urls import path
from . import views

urlpatterns = [
    path('<str:id_patient>/nouvelle/', views.nouvelle_consultation, name='nouvelle_consultation'),
]