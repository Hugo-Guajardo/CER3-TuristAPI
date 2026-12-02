import requests

CONDICIONES = {
    0: "Despejado",
    1: "Parcialmente nublado", 2: "Parcialmente nublado", 3: "Parcialmente nublado",
    45: "Niebla", 48: "Niebla",
    51: "Llovizna", 53: "Llovizna", 55: "Llovizna", 56: "Llovizna", 57: "Llovizna",
    61: "Lluvia", 63: "Lluvia", 65: "Lluvia", 66: "Lluvia", 67: "Lluvia",
    71: "Nieve", 73: "Nieve", 75: "Nieve", 77: "Nieve",
    80: "Chubascos", 81: "Chubascos", 82: "Chubascos",
    95: "Tormenta", 96: "Tormenta", 99: "Tormenta",
}


def obtener_clima(lat, lon):
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=auto&forecast_days=15"
        response = requests.get(url, timeout=5)
        clima = response.json()
        
        daily = clima.get("daily")
        if not daily:
            return []

        pronosticos = []
        for fecha, minima, maxima, codigo in zip(
            daily.get("time", []),
            daily.get("temperature_2m_min", []),
            daily.get("temperature_2m_max", []),
            daily.get("weather_code", []),
        ):
            pronosticos.append({
                "fecha": fecha,
                "minima": minima,
                "maxima": maxima,
                "condicion": CONDICIONES.get(codigo, "Pronóstico no disponible"),
            })

        return pronosticos
    except Exception:
        print("ERROR")
        return []

# lat_tet = -33.05
# lon_test = -71.62
# print(obtener_clima(lat_tet, lon_test))

# url = "https://api.open-meteo.com/v1/forecast?latitude=-33.05&longitude=-71.62&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=auto&forecast_days=14"
# r = requests.get(url, timeout=10)
# print("Status:", r.status_code)
# print("Texto:", r.text[:300])