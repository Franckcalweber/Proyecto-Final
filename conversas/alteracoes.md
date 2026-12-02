# Cambios realizados en el Proyecto Mochileiro

## 1. Organización del programa

- Creamos la función `realisar_viagem()` para organizar las etapas del viaje.
- Agregamos un ciclo `while True` para permitir nuevas consultas sin seleccionar nuevamente el idioma.
- Implementamos una opción para finalizar el programa.

## 2. Integración de la clase Ciudad

- Integramos la clase `Ciudad` del archivo `ciudad.py` al programa principal `main_2.py`.
- Creamos los objetos `origem` y `destino` utilizando los datos obtenidos de la API.
- Implementamos el método `origem.distancia_a(destino)` para calcular la distancia.
- Aplicamos programación orientada a objetos (POO).

## 3. Fórmula de Haversine

- Centralizamos el cálculo de distancia en el archivo `utils.py`.
- Eliminamos la función `calcular_distancia()` duplicada del archivo `api.py`.
- Eliminamos las importaciones que ya no eran necesarias.
- Mantenemos el cálculo de distancia geográfica en línea recta.

## 4. Conversión de kilómetros a millas

- Utilizamos la función `convertir_a_millas()` de `utils.py`.
- Ahora el programa muestra la distancia en kilómetros y millas.
- Adaptamos los mensajes para portugués y español.

## 5. Tiempo estimado de viaje en auto

- Integramos la función `calcular_tiempo_auto()` de `utils.py`.
- Utilizamos una velocidad promedio de 80 km/h.
- Implementamos `formatear_tiempo()` para mostrar horas y minutos.
- Aclaramos que el cálculo se basa en la distancia en línea recta y no en rutas reales por carretera.

## 6. Manejo de errores

- Agregamos `try/except ConnectionError` para manejar errores de conexión en la consulta del clima.
- Implementamos un mensaje de error cuando falla la consulta.
- Utilizamos `continue` para iniciar una nueva consulta de viaje después de ese error.

## 7. Pruebas realizadas

- Probamos viajes entre Ogden y Brasilia.
- Verificamos las distancias en kilómetros y millas.
- Comprobamos los tiempos estimados de avión y auto.
- Confirmamos las consultas del clima, horario, capital, idioma y moneda.
- Probamos el programa en portugués y español.
- Verificamos que el programa continúa funcionando después de eliminar el código duplicado.

## 8. Archivos modificados

- `main_2.py`: integración de la clase Ciudad, conversión de distancias y tiempos de viaje.
- `api.py`: eliminación de la fórmula de Haversine duplicada.
- `utils.py`: funciones utilizadas para cálculos y conversiones.
- `ciudad.py`: clase Ciudad utilizada para representar las ciudades.
- `conversas/alteracoes.md`: documentación de los cambios realizados.
