from django.shortcuts import render, get_list_or_404, redirect
from catalogo.models import Categoria, Experiencia

# Create your views here.
def catalogo(request):
    lista_categoria = Categoria.objects.all()

    data = {
        'categoria':lista_categoria
    }
    return render(request, 'catalogo/catalogo.html', data)

def categoria(request, id_categoria):
    cat = get_list_or_404(Categoria, id_categoria = id_categoria)
    lista_experiencias = Experiencia.objects.filter(
        catalogo__id_categoria=id_categoria).distinct()  
    data = {
        'nombre':cat[0].nombre,
        'desc':cat[0].desc,
        'exps':lista_experiencias,
    }
    return render(request, 'catalogo/categoria.html', data)

def experiencia(request, id_experiencia):
    exp = get_list_or_404(Experiencia, id_Exp = id_experiencia)
    experiencias= exp[0]
    
    data={
        'Nombre':experiencias.nombre,
        'Desc':experiencias.desc,
        'Ubicacion':experiencias.ubicacion,
        'Lat':experiencias.latitud,
        'Long':experiencias.longitud,
        'Fecha':experiencias.fecha,
        'Estado':experiencias.estado,
        'Img':experiencias.img,
        'Precio':experiencias.precio,
        'MaxCap':experiencias.MaxCap,
        'Duracion':experiencias.duracion,
        'Categoria':experiencias.catalogo,
    }
    return render(request, 'catalogo/experiencia.html', data)