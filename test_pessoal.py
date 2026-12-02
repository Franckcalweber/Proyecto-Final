"""Pruebas automatizadas sin conexión a Internet."""
import unittest
from unittest.mock import patch
from io import StringIO
import requests
from utils import calcular_distancia, convertir_a_millas, calcular_tiempo_vuelo, calcular_tiempo_auto, formatear_tiempo
from ciudad import Ciudad
from api import obtener_coordenadas
from main import planear_viaje, consultar_ciudad

DATOS = {"nombre":"Ciudad", "pais":"País", "lat":0, "lon":0}

class Pruebas(unittest.TestCase):
    def test_distancia(self):
        self.assertEqual(calcular_distancia(0,0,0,0), 0)
        self.assertAlmostEqual(calcular_distancia(0,0,0,1),111.195,places=2)
    def test_ciudad(self):
        self.assertAlmostEqual(Ciudad('A','X',0,0).distancia_a(Ciudad('B','X',0,1)),111.195,places=2)
    def test_tiempos(self):
        self.assertEqual(calcular_tiempo_vuelo(800),1)
        self.assertEqual(calcular_tiempo_auto(800),10)
        self.assertEqual(formatear_tiempo(1.999), '2 h 0 min')
        self.assertAlmostEqual(convertir_a_millas(1.609344),1)
    @patch('api.requests.get', side_effect=requests.exceptions.Timeout)
    def test_api_error(self, get):
        with self.assertRaises(ConnectionError):
            obtener_coordenadas('Bogotá')
    @patch('api.requests.get')
    def test_api_no_encontrada(self, get):
        get.return_value.json.return_value = {}
        self.assertIsNone(obtener_coordenadas('AtlantisXYZ'))
    @patch('main.obtener_coordenadas', return_value=None)
    @patch('builtins.input', side_effect=['A','B','km','2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_viaje_no_encontrado(self, salida, entrada, api):
        planear_viaje('es')
        self.assertIn('Origen no encontrado', salida.getvalue())
        self.assertEqual(api.call_count,1)
    @patch('main.obtener_coordenadas', side_effect=ConnectionError)
    @patch('builtins.input', return_value='A')
    @patch('sys.stdout', new_callable=StringIO)
    def test_consulta_error(self, salida, entrada, api):
        consultar_ciudad('es')
        self.assertIn('Error de conexión', salida.getvalue())
    @patch('main.obtener_coordenadas', side_effect=[DATOS, dict(DATOS, lon=1)])
    @patch('builtins.input', side_effect=['A','B','km','2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_viaje_correcto(self, salida, entrada, api):
        planear_viaje('es')
        self.assertIn('111.19 km', salida.getvalue())
        self.assertIn('Tiempo estimado en auto', salida.getvalue())
        self.assertIn('Tiempo estimado en avión', salida.getvalue())
        self.assertIn('línea recta', salida.getvalue())

if __name__ == '__main__':
    unittest.main()
