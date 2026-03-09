from django.shortcuts import render, redirect
from .models import Auto
from .forms import AutoForm


def agregar_auto(request):

    if request.method == 'POST':
        form = AutoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/autos/lista/')

    else:
        form = AutoForm()

    return render(request, 'agregar_auto.html', {'form': form})


def lista_autos(request):

    autos = Auto.objects.all()

    return render(request, 'lista_autos.html', {'autos': autos})