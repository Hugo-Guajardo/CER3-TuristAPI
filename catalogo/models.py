from django.db import models

# Create your models here.
class Categoria(models.Model):
    id_categoria = models.AutoField(primary_key=True)
    nombre = models.CharField()
    desc = models.TextField()

    def __str__(self):
        return self.nombre

class Experiencia(models.Model):
    id_Exp = models.AutoField(primary_key=True)
    catalogo = models.ManyToManyField(Categoria)

    nombre = models.CharField(max_length=50)
    desc = models.TextField()
    ubicacion = models.CharField(max_length=100)
    longitudo = models.FloatField(default=0)
    latitud = models.FloatField(default=0)

    fecha = models.DateField()
    duracion = models.DurationField()

    img = models.URLField()

    precio = models.FloatField(default=0)
    MaxCap = models.IntegerField()
    estado = models.BooleanField(default=True)

    def __str__(self):
        categoria = ", ".join(c.nombre for c in self.catalogo.all())
        return self.nombre + ", " + categoria