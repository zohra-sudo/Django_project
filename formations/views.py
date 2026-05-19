from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Formation
from .forms import FormationForm

def is_admin(user):
    return user.is_authenticated and user.is_staff

@login_required
@user_passes_test(is_admin, login_url='/')
def dashboard_formations(request):
    formations = Formation.objects.all()
    return render(request, 'formations/dashboard.html', {'formations': formations})

@login_required
@user_passes_test(is_admin, login_url='/')
def ajouter_formation(request):
    form = FormationForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Formation ajoutée avec succès !")
        return redirect('dashboard_formations')
    return render(request, 'formations/form_formation.html', {'form': form, 'titre': 'Ajouter une Formation'})

@login_required
@user_passes_test(is_admin, login_url='/')
def modifier_formation(request, pk):
    formation = get_object_or_404(Formation, pk=pk)
    form = FormationForm(request.POST or None, instance=formation)
    if form.is_valid():
        form.save()
        messages.success(request, "Formation modifiée avec succès !")
        return redirect('dashboard_formations')
    return render(request, 'formations/form_formation.html', {'form': form, 'titre': 'Modifier la Formation'})

@login_required
@user_passes_test(is_admin, login_url='/')
def supprimer_formation(request, pk):
    formation = get_object_or_404(Formation, pk=pk)
    if request.method == 'POST':
        formation.delete()
        messages.success(request, "Formation supprimée.")
        return redirect('dashboard_formations')
    return render(request, 'formations/confirmer_suppression.html', {'formation': formation})