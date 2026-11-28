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
    catalogo = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    nombre = models.CharField()
    desc = models.TextField()
    ubicacion = models.CharField()

    fecha = models.DateField()
    duracion = models.DurationField()

    img = models.URLField()

    precio = models.FloatField()
    MaxCap = models.IntegerField()
    estado = models.CharField()

    def __str__(self):
        return self.nombre