from rest_framework import serializers

from catalogo.models import Experiencia
from reservas.models import cupos_disponibles


class ExperienciaSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(source='pk', read_only=True)
    categorias = serializers.SlugRelatedField(source='catalogo', many=True, read_only=True, slug_field='nombre')
    cupos_disponibles = serializers.SerializerMethodField()

    class Meta:
        model = Experiencia
        fields = [
            'id', 'nombre', 'desc', 'ubicacion', 'latitud', 'longitud',
            'fecha', 'duracion', 'img', 'precio', 'MaxCap',
            'categorias', 'cupos_disponibles',
        ]

    def get_cupos_disponibles(self, obj):
        return cupos_disponibles(obj)