from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from formations.models import Formation
from .models import Etudiant

def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.is_staff:
        return redirect('dashboard_formations')
    return redirect('liste_formations')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            error = "Identifiants incorrects. Veuillez réessayer."
    return render(request, 'login.html', {'error': error})

@login_required
def liste_formations(request):
    if request.user.is_staff:
        return redirect('dashboard_formations')
    formations = Formation.objects.all()
    etudiant = None
    try:
        etudiant = request.user.etudiant
    except Etudiant.DoesNotExist:
        pass
    return render(request, 'etudiants/liste_formations.html', {
        'formations': formations,
        'etudiant': etudiant
    })

@login_required
def s_inscrire(request, pk):
    if request.user.is_staff:
        return redirect('dashboard_formations')
    formation = get_object_or_404(Formation, pk=pk)
    etudiant, created = Etudiant.objects.get_or_create(
        user=request.user,
        defaults={
            'nom': request.user.last_name or request.user.username,
            'prenom': request.user.first_name or '',
            'email': request.user.email or '',
        }
    )
    etudiant.formation = formation
    etudiant.save()
    messages.success(request, f"Vous êtes inscrit(e) à la formation : {formation.titre}")
    return redirect('mes_formations')

@login_required
def mes_formations(request):
    if request.user.is_staff:
        return redirect('dashboard_formations')
    etudiant = None
    try:
        etudiant = request.user.etudiant
    except Etudiant.DoesNotExist:
        pass
    return render(request, 'etudiants/mes_formations.html', {'etudiant': etudiant})