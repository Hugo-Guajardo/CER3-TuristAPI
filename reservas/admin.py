from django.contrib import admin
from .models import Reserva


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'experiencia', 'participantes', 'costo_total', 'estado', 'creada')
    list_filter = ('estado',)
