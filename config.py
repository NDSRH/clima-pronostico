"""Configuración central del proyecto clima-pronostico."""

# Puntos de pronóstico (lat, lon)
LOCATIONS = {
    "wtc_montevideo": {
        "name": "Montevideo - World Trade Center",
        "lat": -34.9044,
        "lon": -56.1367,
        # Estaciones de observación usadas para verificar, en orden de preferencia
        "obs_stations": ["SUMU", "86585"],  # Carrasco (METAR), Prado (SYNOP)
    },
    "la_paloma": {
        "name": "La Paloma (Rocha)",
        "lat": -34.6667,
        "lon": -54.1489,
        "obs_stations": ["86565", "SULS"],  # Rocha (SYNOP), Laguna del Sauce (METAR)
    },
}

# Estaciones de observación
STATIONS = {
    "SUMU": {"name": "Carrasco (aeropuerto)", "source": "iem", "meteostat": "86580"},
    "SULS": {"name": "Laguna del Sauce (aeropuerto)", "source": "iem", "meteostat": "86586"},
    "86585": {"name": "Prado (INUMET)", "source": "meteostat"},
    "86565": {"name": "Rocha (INUMET)", "source": "meteostat"},
}

# Modelos de Open-Meteo a comparar
MODELS = [
    "ecmwf_ifs025",
    "gfs_seamless",
    "icon_seamless",
    "gem_seamless",
    "ukmo_seamless",
    "meteofrance_seamless",
    "jma_seamless",
]

# Variables horarias
HOURLY_VARS = [
    "temperature_2m",
    "precipitation",
    "wind_speed_10m",
    "wind_direction_10m",
    "wind_gusts_10m",
]

# Anticipaciones evaluadas (días)
LEAD_DAYS = [1, 3, 7]

# Hora local Uruguay (sin horario de verano)
TZ = "America/Montevideo"

# Umbral para "llueve" (mm por día) y para "llueve en la hora" (mm/h)
RAIN_DAY_MM = 1.0
RAIN_HOUR_MM = 0.2

# Identificación ante MET Norway (exigida por sus Términos de Servicio)
USER_AGENT = "clima-pronostico/0.1 github.com/NDSRH/clima-pronostico"

BACKTEST_START = "2024-01-15"
