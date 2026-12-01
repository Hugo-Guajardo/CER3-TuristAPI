from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from catalogo.models import Experiencia
from .serializers import ExperienciaSerializer


class ExperienciaViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ExperienciaSerializer
    permission_classes = [AllowAny]
    http_method_names = ['get']

    def get_queryset(self):
        #Solo experiencias publicadas, las demás dan 404 al pedirlas por id.
        queryset = Experiencia.objects.filter(estado=True).prefetch_related('catalogo')
        categoria = self.request.query_params.get('categoria')
        if categoria and categoria.isdigit():
            queryset = queryset.filter(catalogo__pk=categoria)
        return queryset