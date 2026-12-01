from django.db import models

# Create your models here.
class Categoria(models.Model):
    id_categoria = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    desc = models.TextField(max_length=200)

    def __str__(self):
        return self.nombre

class Experiencia(models.Model):
    id_Exp = models.AutoField(primary_key=True)
    catalogo = models.ManyToManyField(Categoria)

    nombre = models.CharField(max_length=50)
    desc = models.TextField()
    ubicacion = models.CharField(max_length=100)
    longitud = models.FloatField(default=0)
    latitud = models.FloatField(default=0)

    fecha = models.DateField()
    duracion = models.DurationField()

    img = models.URLField()

    precio = models.FloatField(default=0)
    MaxCap = models.IntegerField()
    estado = models.BooleanField(default=True)

    @property
    def cupos_disponibles(self):
        from reservas.models import cupos_disponibles
        return cupos_disponibles(self)

    def __str__(self):
        return self.nombre