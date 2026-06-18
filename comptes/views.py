from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


def connexion(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.role == 'ACCUEIL':
                return redirect('accueil')
            elif user.role == 'MEDECIN':
                return redirect('medecin')
            elif user.role == 'PATIENT':
                return redirect('patient')
    else:
        form = AuthenticationForm()
    return render(request, 'connexion.html', {'form': form})


@login_required
def accueil(request):
    return render(request, 'accueil.html')

@login_required
def medecin(request):
    return render(request, 'medecin.html')

@login_required
def patient(request):
    return render(request, 'patient.html')


def deconnexion(request):
    logout(request)
    return redirect('connexion')