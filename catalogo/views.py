from django.shortcuts import render, get_list_or_404, redirect
from catalogo.models import Categoria, Experiencia
from catalogo.clima import obtener_clima
from datetime import timedelta
from django.utils import timezone
from decimal import Decimal, InvalidOperation
from django.db.models import Q


def _parse_coord(valor):
    try:
        return Decimal(str(valor).replace(",", ".").strip())
    except (InvalidOperation, ValueError, TypeError):
        return None
# Create your views here.
def index(request):
    hoy = timezone.localdate()
    limite = hoy + timedelta(days=14)

    qs = Experiencia.objects.filter(
        estado=True,
        fecha__gte=hoy,
        fecha__lte=limite,
    ).order_by("fecha")

    experiencias_cercanas = []
    for exp in qs:
        pronosticos = obtener_clima(exp.latitud, exp.longitud)
        fecha_str = exp.fecha.isoformat() if exp.fecha else None
        clima_dia = next((d for d in pronosticos if d.get("fecha") == fecha_str), None)
        experiencias_cercanas.append({
            "experiencia": exp,
            "clima": clima_dia,
        })

    return render(request, "catalogo/index.html", {
        "experiencias_cercanas": experiencias_cercanas,
    })

def catalogo(request):
    lista_categoria = Categoria.objects.all()

    data = {
        'categoria':lista_categoria
    }
    return render(request, 'catalogo/catalogo.html', data)

def categoria(request, id_categoria):
    cat = get_list_or_404(Categoria, id_categoria=id_categoria)

    base_qs = Experiencia.objects.filter(estado=True, catalogo__id_categoria=id_categoria).distinct()

    nombres_unicos = sorted({exp.nombre for exp in base_qs if exp.nombre})
    fechas_unicas = sorted({exp.fecha for exp in base_qs if exp.fecha})

    # Ubicaciones únicas basadas en (latitud, longitud)
    ubicaciones_map = {}
    for exp in base_qs:
        lat_dec = _parse_coord(exp.latitud)
        lon_dec = _parse_coord(exp.longitud)
        if lat_dec is not None and lon_dec is not None:
            clave = f"{lat_dec}|{lon_dec}"
            if clave not in ubicaciones_map:
                etiqueta = exp.ubicacion or f"Lat {lat_dec}, Lon {lon_dec}"
                ubicaciones_map[clave] = {
                    "valor": clave,
                    "etiqueta": f"{etiqueta} ({lat_dec}, {lon_dec})",
                }
    ubicaciones_unicas = sorted(ubicaciones_map.values(), key=lambda u: u["etiqueta"])

    nombre_filtro = request.GET.get("nombre", "").strip()
    fecha_filtro = request.GET.get("fecha", "").strip()
    ubicacion_filtro = request.GET.get("ubicacion", "").strip()
    q = request.GET.get("q", "").strip()
    hoy = timezone.localdate()
    limite = hoy + timedelta(days=14)

    resultados = base_qs

    if q:
        resultados = resultados.filter(Q(nombre__icontains=q) | Q(desc__icontains=q))

    if nombre_filtro:
        resultados = resultados.filter(nombre=nombre_filtro)

    if fecha_filtro:
        resultados = resultados.filter(fecha=fecha_filtro)

    if ubicacion_filtro and "|" in ubicacion_filtro:
        partes = ubicacion_filtro.split("|", 1)
        lat_filtro = _parse_coord(partes[0])
        lon_filtro = _parse_coord(partes[1])
        if lat_filtro is not None and lon_filtro is not None:
            resultados = resultados.filter(latitud=lat_filtro, longitud=lon_filtro)

    data = {
        "nombre": cat[0].nombre,
        "desc": cat[0].desc,
        "exps": resultados,
        "nombres_unicos": nombres_unicos,
        "fechas_unicas": fechas_unicas,
        "ubicaciones_unicas": ubicaciones_unicas,
        "filtro_nombre": nombre_filtro,
        "filtro_fecha": fecha_filtro,
        "filtro_ubicacion": ubicacion_filtro,
        "filtro_q": q,
        "hoy": hoy,
        "limite": limite,
    }
    return render(request, "catalogo/categoria.html", data)

def experiencia(request, id_experiencia):
    exp = get_list_or_404(Experiencia, id_Exp=id_experiencia, estado=True)
    experiencias = exp[0]

    clima = obtener_clima(experiencias.latitud, experiencias.longitud)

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

    if experiencias.cupos_disponibles <= 0:
        experiencias.estado = False
    else:
        experiencias.estado = True
        
    data = {
        'id_Exp': experiencias.id_Exp,
        "Nombre": experiencias.nombre,
        "Desc": experiencias.desc,
        "Ubicacion": experiencias.ubicacion,
        "Lat": experiencias.latitud,
        "Long": experiencias.longitud,
        "Fecha": experiencias.fecha,
        "Estado": experiencias.estado,
        "Img": experiencias.img,
        "Precio": experiencias.precio,
        "MaxCap": experiencias.cupos_disponibles, 
        "Duracion": experiencias.duracion,
        "Categoria": experiencias.catalogo,
        "Clima": clima if dentro_14_dias else [],
        "ClimaDia": clima_dia,
        "Dentro14Dias": dentro_14_dias,
    }
    return render(request, "catalogo/experiencia.html", data)