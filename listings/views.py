from django.shortcuts import render, redirect 
from .models import Agent, Pret
from .forms import PretForm 
from django.contrib import messages
from django.contrib.auth.decorators import login_required

@login_required

def agent_list(request):
    agents = Agent.objects.all()
    prets = Pret.objects.all()
    return render(request, 'listings/agent_list.html', {
        'agents': agents,
        'prets': prets
    })

# --- TA NOUVELLE VUE (À AJOUTER) ---
@login_required

def pret_create(request):
    if request.method == 'POST':
        form = PretForm(request.POST)
        if form.is_valid():
            form.save() # Enregistre en base de données
            messages.success(request, "Le prêt a été enregistré avec succès !")
            return redirect('agent-list') # Redirige vers le tableau
    else:
        form = PretForm() # Affiche le formulaire vide au début
    
    return render(request, 'listings/pret_form.html', {'form': form})