"""
"""
 
"""Consultas a APIs públicas para Información del Viajero."""

import requests
from datetime import datetime
from zoneinfo import ZoneInfo
GEOCODING = "https://geocoding-api.open-meteo.com/v1/search"
CLIMA = "https://api.open-meteo.com/v1/forecast"
PAISES = "https://countries.dev/alpha/"
HORA = "https://timeapi.io/api/v1/time/current/zone"

def obtener_coordenadas(ciudad, idioma="es"):
    """Obtiene nombre, país, coordenadas y zona horaria."""
    parametros = {
        "name": ciudad.strip(),
        "count": 1,
        "language": idioma,
        "format": "json"
    }

    try:
        respuesta = requests.get(
            GEOCODING, params=parametros, timeout=10
        )
        respuesta.raise_for_status()
        datos = respuesta.json()
 
        resultados = datos.get("results", [])

        if not resultados:
            return None

        lugar = resultados[0]

        return {
            "nombre": lugar.get("name", ciudad),
            "pais": lugar.get("country", ""),
            "codigo_pais": lugar.get("country_code", ""),
            "lat": lugar["latitude"],
            "lon": lugar["longitude"],
            "zona_horaria": lugar.get("timezone", "")  
        }

    except requests.exceptions.Timeout:
        print("Tiempo agotado / Tempo esgotado.")
        return None

    except requests.exceptions.RequestException:
        print("Error de conexión / Erro de conexão.")
        return None

    except (ValueError, KeyError, TypeError):
        print("Respuesta inválida / Resposta inválida.")
        return None


def obtener_clima(lat, lon, zona_horaria="auto"):
    """Consulta la temperatura actual en grados Celsius."""
    parametros = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m",
        "timezone": zona_horaria or "auto"
    }

    try:
        respuesta = requests.get(
            CLIMA, params=parametros, timeout=10
        )
        respuesta.raise_for_status()
        #print(respuesta.raise_for_status)
        datos = respuesta.json()
        return datos["current"]["temperature_2m"]

    except (requests.exceptions.RequestException,
            ValueError, KeyError, TypeError):
        return None


def obtener_datos_pais(codigo):
    """Obtiene capital y moneda utilizando REST Countries."""
    if not codigo:
        return None

    try:
        respuesta = requests.get(
            PAISES + codigo,
            timeout=10
        )
        respuesta.raise_for_status()

        datos = respuesta.json()
        #print(datos)

        capitales = datos["capital"]
        monedas = datos["currencies"][0]["name"]
        idioma = datos["languages"][0]["name"]

        return {
            "capital": capitales if capitales else None,
            "moneda": monedas,
            "lingua": idioma
        }

    except (requests.exceptions.RequestException,
            ValueError, KeyError, TypeError, AttributeError) as erro:
        print(erro)
        return None
    

def obtener_hora(zona_horaria):
    try:
        hora_atual = datetime.now(ZoneInfo(zona_horaria))
        return hora_atual.strftime("%H:%M")
    except Exception as error:
                print(error)
                
                return None


def calcular_tiempo_vuelo(distancia_km):
    tempo = distancia_km / 850
    horas = int(tempo)
    parte_decimal = tempo - horas 
    minutos = round(parte_decimal * 60)
    
    if minutos == 60:
        horas == + 1
        minutos = 0
         
    return horas, minutos