from django.shortcuts import render, get_list_or_404, redirect
from catalogo.models import Categoria, Experiencia
from catalogo.clima import obtener_clima
from datetime import timedelta
from django.utils import timezone

# Create your views here.
def index(request):
    return render(request, 'catalogo/index.html')

def catalogo(request):
    lista_categoria = Categoria.objects.all()

    data = {
        'categoria':lista_categoria
    }
    return render(request, 'catalogo/catalogo.html', data)

def categoria(request, id_categoria):
    cat = get_list_or_404(Categoria, id_categoria=id_categoria)

    base_qs = Experiencia.objects.filter(
        catalogo__id_categoria=id_categoria
    ).distinct()

    nombres_unicos = sorted({exp.nombre for exp in base_qs if exp.nombre})
    fechas_unicas = sorted({exp.fecha for exp in base_qs if exp.fecha})
    precios_unicos = sorted({exp.precio for exp in base_qs if exp.precio is not None})

    nombre_filtro = request.GET.get("nombre", "").strip()
    fecha_filtro = request.GET.get("fecha", "").strip()
    estado_filtro = request.GET.get("estado", "").strip()
    valor_filtro = request.GET.get("valor", "").strip()

    resultados = base_qs

    if nombre_filtro:
        resultados = resultados.filter(nombre=nombre_filtro)

    if fecha_filtro:
        resultados = resultados.filter(fecha=fecha_filtro)

    if estado_filtro in ("True", "False"):
        estado_bool = estado_filtro == "True"
        resultados = resultados.filter(estado=estado_bool)

    if valor_filtro:
        resultados = resultados.filter(precio=valor_filtro)

    data = {
        "nombre": cat[0].nombre,
        "desc": cat[0].desc,
        "exps": resultados,
        "nombres_unicos": nombres_unicos,
        "fechas_unicas": fechas_unicas,
        "precios_unicos": precios_unicos,
        "filtro_nombre": nombre_filtro,
        "filtro_fecha": fecha_filtro,
        "filtro_estado": estado_filtro,
        "filtro_valor": valor_filtro,
    }
    return render(request, "catalogo/categoria.html", data)

def experiencia(request, id_experiencia):
    exp = get_list_or_404(Experiencia, id_Exp=id_experiencia)
    experiencias = exp[0]

    clima = obtener_clima(experiencias.latitud, experiencias.longitud)
    print("CLIMA EN VISTA:", clima)

    fecha_raw = experiencias.fecha
    if hasattr(fecha_raw, "date"):
        if timezone.is_aware(fecha_raw):
            fecha_exp = timezone.localtime(fecha_raw).date()
        else:
            fecha_exp = fecha_raw.date()
    else:
        fecha_exp = fecha_raw

    hoy = timezone.localdate()
    dentro_14_dias = bool(fecha_exp and (hoy <= fecha_exp <= hoy + timedelta(days=14)))
    fecha_str = fecha_exp.isoformat() if fecha_exp else None

    clima_dia = None
    if isinstance(clima, list) and fecha_str:
        clima_dia = next((d for d in clima if str(d.get("fecha"))[:10] == fecha_str), None)

    data = {
        "Nombre": experiencias.nombre,
        "Desc": experiencias.desc,
        "Ubicacion": experiencias.ubicacion,
        "Lat": experiencias.latitud,
        "Long": experiencias.longitud,
        "Fecha": experiencias.fecha,
        "Estado": experiencias.estado,
        "Img": experiencias.img,
        "Precio": experiencias.precio,
        "MaxCap": experiencias.MaxCap,
        "Duracion": experiencias.duracion,
        "Categoria": experiencias.catalogo,
        "Clima": clima,
        "ClimaDia": clima_dia,
        "Dentro14Dias": dentro_14_dias,
    }
    return render(request, "catalogo/experiencia.html", data)