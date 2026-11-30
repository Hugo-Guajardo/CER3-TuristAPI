from django.conf import settings
from django.db import models


class Reserva(models.Model):
    ESTADOS = [
        ('ACTIVA', 'Activa'),
        ('CANCELADA', 'Cancelada'),
    ]

    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reservas')
    experiencia = models.ForeignKey('catalogo.Experiencia', on_delete=models.PROTECT, related_name='reservas')
    participantes = models.PositiveIntegerField()
    costo_total = models.FloatField()
    estado = models.CharField(max_length=10, choices=ESTADOS, default='ACTIVA')
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creada']

    def __str__(self):
        return f'Reserva {self.id} - {self.cliente} - {self.experiencia.nombre}'
