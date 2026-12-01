"""Funciones de cálculo de distancias y tiempos."""
from math import radians, sin, cos, asin, sqrt

R = 6371
VELOCIDAD_AVION = 800  # km/h
VELOCIDAD_AUTO = 80  # km/h
VELOCIDAD_PIE = 5  # km/h, ritmo promedio de caminata


def calcular_distancia(lat1, lon1, lat2, lon2):
    """Devuelve la distancia aproximada en línea recta, en km."""
    lat1, lon1, lat2, lon2 = map(radians, (lat1, lon1, lat2, lon2))
    a = sin((lat2-lat1)/2)**2 + cos(lat1)*cos(lat2)*sin((lon2-lon1)/2)**2
    return 2 * R * asin(sqrt(max(0, min(1, a))))


def convertir_a_millas(distancia_km):
    return distancia_km / 1.609344


def calcular_tiempo_vuelo(distancia_km):
    return distancia_km / VELOCIDAD_AVION


def calcular_tiempo_auto(distancia_km):
    return distancia_km / VELOCIDAD_AUTO


def calcular_tiempo_pie(distancia_km):
    return distancia_km / VELOCIDAD_PIE


def formatear_tiempo(horas_decimales):
    minutos_totales = round(horas_decimales * 60)
    horas, minutos = divmod(minutos_totales, 60)
    return f"{horas} h {minutos} min"
