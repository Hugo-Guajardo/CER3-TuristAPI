# CER3-TuristAPI

Plataforma web de una agencia de turismo desarrollada con Django y Django REST Framework. Permite explorar experiencias turísticas, reservar cupos, consultar el pronóstico del tiempo y ofrece una API REST pública de solo lectura.

## Integrantes

- Hugo Guajardo
- Vicente Pérez 

## Funcionalidades

- **Visitante:** explora el catálogo por categoría, busca y filtra por nombre, fecha y ubicación, y ve el detalle con cupos disponibles y pronóstico del tiempo (próximos 14 días).
- **Cliente:** inicia sesión, reserva cupos, consulta y cancela sus propias reservas.
- **Administrador:** gestiona categorías, experiencias y usuarios desde Django Admin.
- **Sistema externo:** consulta las experiencias publicadas mediante la API REST.

## Instalación y ejecución

Requiere Python 3.11 o superior.

1. Clonar el repositorio y entrar a la carpeta:
   ```
   git clone [https://github.com/Hugo-Guajardo/CER3-TuristAPI.git]
   cd CER3-TuristAPI
   ```
2. Crear y activar el entorno virtual:
   - Windows: `python -m venv venv` y luego `venv\Scripts\Activate.ps1`
   - macOS / Linux: `python3 -m venv venv` y luego `source venv/bin/activate`
3. Instalar las dependencias:
   ```
   python -m pip install -r requirements.txt
   ```
4. Crear la base de datos:
   ```
   python manage.py migrate
   ```
5. Cargar los datos de demostración (categorías y experiencias):
   ```
   python manage.py loaddata demo
   ```
6. Crear el administrador (se pide usuario y una contraseña a elección):
   ```
   python manage.py createsuperuser
   ```
7. Ejecutar el servidor y abrir http://127.0.0.1:8000/
   ```
   python manage.py runserver
   ```

## Configuración

El proyecto funciona sin configurar nada. Opcionalmente se pueden definir las variables de entorno `SECRET_KEY` y `DEBUG` (`True` o `False`). No se publican contraseñas ni claves en el repositorio.

## Datos de demostración y usuarios

- `demo.json` incluye las categorías y experiencias. Las fechas corresponden a diciembre de 2026: para ver el pronóstico, editar la fecha de una experiencia en `/admin/` a un día dentro de los próximos 14 días.
- Las cuentas de clientes se crean desde `/admin/` → Usuarios → Añadir usuario (no se necesita marcar "Es staff"). No hay formulario de registro, según el enunciado.
- Sugerencia para probar: crear `cliente1` y `cliente2` y comprobar que cada uno ve solo sus reservas.

## Reglas de las reservas

- Solo se reservan experiencias publicadas y con fecha vigente.
- Los participantes deben ser mayor que 0 y no superar los cupos disponibles.
- El costo total es el precio por persona por la cantidad de participantes.
- Los cupos disponibles son la capacidad máxima menos los participantes de las reservas activas, por lo que cancelar libera cupos.
- Cada cliente consulta y cancela solo sus reservas. Las validaciones se hacen en el servidor.

## Pronóstico del tiempo

Se consume la API de [Open-Meteo](https://open-meteo.com/) desde el servidor, usando las coordenadas de cada experiencia. Solo se muestra para experiencias dentro de los próximos 14 días. Si el servicio no responde o no hay datos para la fecha, se muestra "Pronóstico no disponible" y la aplicación sigue funcionando.

## API REST

API pública, sin autenticación y de solo lectura. Solo muestra experiencias publicadas y no incluye reservas ni datos de clientes.

| Método | Endpoint | Descripción | Respuestas |
|---|---|---|---|
| GET | `/api/experiencias/` | Lista las experiencias publicadas | 200 |
| GET | `/api/experiencias/{id}/` | Detalle de una experiencia publicada | 200, 404 |
| GET | `/api/experiencias/?categoria={id}` | Lista filtrada por categoría | 200 |

**Parámetros:** `categoria` (opcional): número con el id de la categoría. Si no es un número, se ignora el filtro.

**Métodos admitidos:** solo `GET`. POST, PUT, PATCH, DELETE, HEAD y OPTIONS responden `405 Method Not Allowed`.

**Ejemplo de respuesta** (`GET /api/experiencias/1/`, código 200):

```json
{
  "id": 1,
  "nombre": "Volcán Villarrica",
  "desc": "Ascenso guiado al cráter del volcán Villarrica, con equipo de montaña incluido y vistas al lago y a la cordillera. Incluye guías certificados y seguro.",
  "ubicacion": "Pucón",
  "latitud": -39.28,
  "longitud": -71.95,
  "fecha": "2026-12-05",
  "duracion": "08:00:00",
  "img": "https://th.bing.com/th/id/OIP.fu-nTEM2ce8ncl0Eec1LAgHaEK?w=302&h=180&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3",
  "precio": 45000,
  "MaxCap": 10,
  "categorias": [
    "Aventura",
    "Naturaleza"
  ],
  "cupos_disponibles": 8
}
```

**Experiencia inexistente o no publicada** (`GET /api/experiencias/9999/`, código 404):

```json
{"detail": "No Experiencia matches the given query."}
```

**Método no permitido** (por ejemplo `POST /api/experiencias/`, código 405):

```
HTTP/1.1 405 Method Not Allowed
Allow: GET
Content-Type: application/json

{"detail":"Método \"POST\" no permitido."}
```

## Estructura del proyecto

- `config/`: configuración y URLs del proyecto.
- `catalogo/`: modelos de categorías y experiencias, catálogo, detalle y servicio del clima.
- `reservas/`: modelo de reservas, login y logout, reservar, mis reservas y cancelar.
- `api/`: API REST con Django REST Framework.git add README.md
- `templates/` y `static/`: plantilla base, login y archivos estáticos.git add README.md