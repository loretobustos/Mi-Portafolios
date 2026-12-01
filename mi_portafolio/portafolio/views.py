from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Proyecto, Mensaje
from .forms import ContactoForm

def home(request):
    proyectos = Proyecto.objects.all().order_by('-id')
    
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            Mensaje.objects.create(
                nombre=form.cleaned_data['nombre'],
                email=form.cleaned_data['email'],
                asunto=form.cleaned_data['asunto'],
                contenido=form.cleaned_data['contenido']
            )
            messages.success(request, '¡Mensaje enviado correctamente!')
            return redirect('home')
    else:
        form = ContactoForm()

    contexto = {
        'proyectos': proyectos,
        'form': form
    }
    return render(request, 'home.html', contexto)
