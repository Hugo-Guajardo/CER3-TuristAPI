from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST
from catalogo.models import Experiencia
from .forms import ReservaForm
from .models import Reserva, cupos_disponibles


@login_required
def reservar(request, pk):
    # Si la experiencia no existe o no está publicada (estado=True), da 404.
    experiencia = get_object_or_404(Experiencia, pk=pk, estado=True)
    # Una experiencia de hoy todavía se puede reservar; solo las de días anteriores no.
    vencida = experiencia.fecha < timezone.localdate()

    # Si la fecha ya pasó, el POST se ignora y no se crea nada.
    if request.method == 'POST' and not vencida:
        form = ReservaForm(request.POST, experiencia=experiencia)
        # is_valid() revisa participantes >= 1 y que no superen los cupos.
        if form.is_valid():
            participantes = form.cleaned_data['participantes']
            # El costo lo calcula el servidor, no viene del formulario.
            Reserva.objects.create(
                cliente=request.user,
                experiencia=experiencia,
                participantes=participantes,
                costo_total=experiencia.precio * participantes,
            )
            messages.success(request, 'Reserva realizada con éxito.')
            return redirect('mis_reservas')
    else:
        form = ReservaForm(experiencia=experiencia)

    contexto = {
        'experiencia': experiencia,
        'form': form,
        'vencida': vencida,
        'cupos': cupos_disponibles(experiencia),
    }
    return render(request, 'reservas/reservar.html', contexto)


@login_required
def mis_reservas(request):
    # Filter trae solo las reservas del usuario con sesión. Un cliente nunca ve las de otro (RF05)
    #Select trae cada reserva junto con su experiencia en una sola consulta.
    reservas = Reserva.objects.filter(cliente=request.user).select_related('experiencia')
    return render(request, 'reservas/reservas_propias.html', {'reservas': reservas})


@login_required
#Si alguien abre /reservas/cancelar/3/ en el navegador, recibe un 405 y no cancela nada.
@require_POST
def cancelar(request, pk):
    #Si intentas cancelar una reserva de otro cliente, la búsqueda no la encuentra y da 404.
    reserva = get_object_or_404(Reserva, pk=pk, cliente=request.user)
    #Cancelar solo cambia el estado a CANCELADA, no se borra nada.
    if reserva.estado == 'ACTIVA':
        reserva.estado = 'CANCELADA'
        reserva.save()
        messages.success(request, 'Reserva cancelada. Los cupos quedaron liberados.')
    else:
        messages.info(request, 'Esa reserva ya estaba cancelada.')
    return redirect('mis_reservas')