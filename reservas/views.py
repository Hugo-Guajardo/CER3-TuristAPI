from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Reserva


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


